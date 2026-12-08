# divinate

divinate collects and preserves technical evidence for security review and compliance. it reads how a team develops and releases software from github, gitlab, and azure devops, keeps what it read in a local directory, and checks it against the rules the team says it works by. it is built by cyberwitchery.

divinate is in early development. it is open source and runs today, but its sources, outputs and interfaces are still changing.

- source and documentation: https://github.com/cyberwitchery/divinate
- discuss an application: contact@cyberwitchery.com

## what it is for

you review your company's secure development policy and find a sentence like this: "every ticket tagged security must be triaged within 7 days and closed within 30. if a merge request was made to close it, it has to be reviewed by someone other than the author." how would you check that this is how everyone actually works?

questions like this come up in audits, security questionnaires, and certifications such as iso 27001 or soc 2. they usually get answered by clicking through settings pages, taking screenshots, and hoping nothing changed in between. divinate is for whoever has to answer them: an engineer, a security or compliance lead, a cto, or an auditor checking someone else's answer.

## collect, then check

`divinate collect github:acme/shop` reads the repository's settings, its issues and pull requests of the last 90 days, the reviews and ci results on each, its releases, and its scanner alerts. everything is stored as the platform returned it, in a directory called `evidence/`. every run adds to the directory, so collecting on a schedule builds a history.

the rule from above, written for divinate:

```yaml
process: security tickets
items:
  kind: ticket
  label: security
steps:
  - name: triaged
    event: comment
    by: someone else
    within: 7d
  - name: closed
    event: closed
    within: 30d
  - name: fix reviewed
    linked: change
    event: approval
    by: someone else
    before: merge
```

`divinate check security-tickets.yaml` prints every ticket with a result for each step. rules can also be about pull requests (approved by as many people as the branch requires, after the last commit, with every required check passed), about branches (a review is required, nobody pushes directly), and about releases (an sbom is attached).

## five results, no scores

every step gets one of five results:

- **kept**: it happened, and in time.
- **broken**: it did not, and the output says why and names the item.
- **pending**: the deadline has not passed yet.
- **cannot tell**: divinate could not read what it needed, for instance because the token lacks a permission, and says what is missing.
- **n/a**: the step does not apply to this item.

there are no scores or confidence levels. this is a real check of bug reports in divinate's own repository:

```text
item                              answered     resolved     fix reviewed
github:cyberwitchery/divinate#27  broken       kept         broken
github:cyberwitchery/divinate#28  broken       pending      n/a
github:cyberwitchery/divinate#40  broken       kept         kept

not kept
  github:cyberwitchery/divinate#27 · fix reviewed: broken, github:cyberwitchery/divinate#64: merge without approval by someone else before it
  github:cyberwitchery/divinate#28 · resolved: pending, closed due by 2026-11-30T14:33:49Z
```

## finding nothing is not proof

a list that could not be read to the end is recorded as a gap, with the reason. divinate does not treat the part it saw as the whole, so a rule about "every" pull request answers `cannot tell` when the list of pull requests is incomplete. settings and history are kept apart as well: that a branch requires a review today says nothing about whether last month's changes were reviewed, and each is checked from its own evidence.

a question like "were the reviews adequate?" has a part records can settle and a part they cannot. divinate answers the first and leaves the second with a person.

## history

no collection is overwritten. `divinate ledger` puts the collections of a repository side by side and marks what changed between them, such as a branch that stopped requiring a review. branch settings are recorded as of each collection, and a rule about a merged change is held to the settings recorded around its merge.

## anyone can check the record

`divinate verify` checks the whole directory offline: every stored response against its checksum, and every collection against the responses it was built from. it needs no network access and no login. hand `evidence/` to an auditor and they can verify it and run their own rules on it.

verification shows that the directory is intact. it cannot show that the platform reported the truth, and the directory is not signed. an auditor who needs more can collect with read access themselves.

## frameworks

a rule can be mapped to a requirement of a standard or a policy, with a note on what it does not establish. the output then lists every requirement with the rules that speak to it and what they found, and names the requirements that have no rule yet. divinate does not decide whether a requirement is met.

## working with it from an agent

divinate has an agent skill that lets an agent collect, write and check a process definition, and report the results without overstating them. copy the `skills/divinate` directory from the repository into your agent's skills directory, for example `~/.claude/skills/divinate` for claude code. source: https://github.com/cyberwitchery/divinate/blob/main/skills/divinate/SKILL.md

## packs

a pack is a small program, in any language, that adds to what divinate can do. it is declared in `divinate.yaml`. a pack can judge things a rule cannot express (is the checklist in the description filled in?), ship ready-made rules with their mapping to a framework, or read another system. the repository has a pack that reads the sboms attached to a repository's releases and records known vulnerabilities in them from osv.dev.

a pack is started without your tokens unless you name them for it, and what a source pack reads is stored and verified like everything else.

software change governance is our maintained commercial pack. it defines stable controls for review, direct pushes, and build validation on github, gitlab, and azure devops, with a mapping to iso/iec 27001:2022.

## scope

divinate runs locally. it is not a scanner, a hosted service, or a dashboard, and it does not decide whether you are compliant. it answers the technical questions underneath that decision. the core is apache-2.0; packs carry their own licences.
