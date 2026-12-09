"""upload the site over webdav, then tell indexnow which pages changed.

    python publish.py            upload, then submit the changed pages
    python publish.py --dry-run  list what would be uploaded and submitted

only site files are uploaded, picked by extension, so config.py (which holds
the webdav credentials), the repo's own readme and anything under a dot
directory other than .well-known never leave this machine. nothing on the
server is deleted. the webdav settings live in config.py, as in the log:
`opts` for the client and `remote_root` for the site root.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://cyberwitchery.com/"

SITE_EXTENSIONS = (".html", ".md", ".css", ".svg", ".png", ".pdf", ".txt", ".xml")
NOT_SITE = {"readme.md", "requirements.txt"}

# indexnow tells bing, yandex and the other participating engines which pages
# changed. the key file sits at the site root and is uploaded with it.
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"
INDEXNOW_KEY = "80d6f4e59af064a81bf88bcd96f903fb"
INDEXNOW_STATE = os.path.join(ROOT, ".indexnow.json")


def site_files():
    """every file that belongs on the server, as a path relative to the repo."""
    out = []
    for root_dir, dirs, files in os.walk(ROOT):
        rel_dir = os.path.relpath(root_dir, ROOT)
        dirs[:] = sorted(
            d
            for d in dirs
            if not d.startswith(".") or (rel_dir == "." and d == ".well-known")
        )
        for name in sorted(files):
            rel = os.path.normpath(os.path.join(rel_dir, name))
            if name.endswith(SITE_EXTENSIONS) and rel not in NOT_SITE:
                out.append(rel)
    return out


def upload_files(files):
    from webdav3.client import Client
    from webdav3.exceptions import ConnectionException, NoConnection, WebDavException

    from config import opts, remote_root

    c = Client(opts)
    failed = []
    made = set()
    for rel in files:
        rel_dir = os.path.dirname(rel)
        if rel_dir and rel_dir not in made:
            remote_dir = f"{remote_root}/{rel_dir}"
            try:
                if not c.check(remote_dir):
                    c.mkdir(remote_dir)
                made.add(rel_dir)
            except (ConnectionException, NoConnection) as e:
                sys.exit(f"ERROR: connection lost creating {rel_dir}: {e}")
            except WebDavException as e:
                print(f"ERROR: failed to create {rel_dir}: {e}", file=sys.stderr)
                failed.append(rel)
                continue
        try:
            c.upload_sync(
                remote_path=f"{remote_root}/{rel}",
                local_path=os.path.join(ROOT, rel),
            )
        except (ConnectionException, NoConnection) as e:
            sys.exit(f"ERROR: connection lost uploading {rel}: {e}")
        except WebDavException as e:
            print(f"ERROR: failed to upload {rel}: {e}", file=sys.stderr)
            failed.append(rel)
    if failed:
        sys.exit(f"ERROR: {len(failed)} file(s) failed to upload: {', '.join(failed)}")
    print(f"uploaded {len(files)} file(s)")


def digest(rel):
    with open(os.path.join(ROOT, rel), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def indexed_pages():
    """the pages search engines should know about, by url, with a hash of each:
    the sitemap, the markdown twins of its pages, and llms.txt."""
    with open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8") as f:
        locs = re.findall(r"<loc>(.*?)</loc>", f.read())
    pages = {}
    for url in locs:
        path = url[len(SITE) :]
        rel = path if path.endswith(".html") else (path or "index") + ".html"
        pages[url] = digest(rel)
        twin = rel[: -len(".html")] + ".md"
        if os.path.isfile(os.path.join(ROOT, twin)):
            pages[SITE + twin] = digest(twin)
    pages[SITE + "llms.txt"] = digest("llms.txt")
    return pages


def changed_pages(pages):
    try:
        with open(INDEXNOW_STATE, encoding="utf-8") as f:
            previous = json.load(f)
    except FileNotFoundError:
        previous = {}
    return [url for url, h in pages.items() if previous.get(url) != h]


def notify_indexnow(pages):
    """submit the pages that changed since the last accepted submission."""
    changed = changed_pages(pages)
    if not changed:
        print("indexnow: no changed pages")
        return

    body = json.dumps(
        {
            "host": "cyberwitchery.com",
            "key": INDEXNOW_KEY,
            "keyLocation": f"{SITE}{INDEXNOW_KEY}.txt",
            "urlList": changed,
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        INDEXNOW_ENDPOINT,
        data=body,
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            status = resp.status
    except urllib.error.HTTPError as e:
        status = e.code
    except urllib.error.URLError as e:
        print(f"WARNING: indexnow not reached: {e.reason}", file=sys.stderr)
        return

    # 200 is accepted; 202 is accepted while the key file is still being checked
    if status not in (200, 202):
        print(
            f"WARNING: indexnow refused the submission: HTTP {status}", file=sys.stderr
        )
        return
    with open(INDEXNOW_STATE, "w", encoding="utf-8") as f:
        json.dump(pages, f, indent=2, sort_keys=True)
    print(f"indexnow: submitted {len(changed)} page(s), HTTP {status}")


def main(dry_run=False):
    files = site_files()
    pages = indexed_pages()
    if dry_run:
        print("would upload:")
        print("\n".join(f"  {f}" for f in files))
        print("would submit to indexnow:")
        print("\n".join(f"  {u}" for u in changed_pages(pages)) or "  nothing")
        return
    upload_files(files)
    notify_indexnow(pages)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="upload the cyberwitchery site and notify indexnow"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="list what would be uploaded and submitted, change nothing",
    )
    args = parser.parse_args()
    main(dry_run=args.dry_run)
