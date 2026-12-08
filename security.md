# application security consulting

architecture and threat-model reviews, application security strategy, and an isms and secure development lifecycle your teams can work with.

- book a call: https://cal.com/cyberwitchery
- contact: contact@cyberwitchery.com

## the fix belongs in the program

- **where we work**: the bug is in the program, and the fix belongs there too. we prefer small changes that can be verified in the code over controls wrapped around it.
- **defaults over manuals**: defaults and guardrails are cheaper and scale better than manuals and training. we put them in ci, where they run on every change.

## what we take on

- **architecture & threat-model reviews**: how a system is built, where it can be attacked, and what to change first. netbox-secrets: a disclosure: https://cyberwitchery.com/log/netbox-secrets-validation-hash.html
- **secure coding & hardening**: review of security-critical code, the bugs that matter, and the patterns that prevent them. output encoding for xss defense: https://cyberwitchery.com/log/contextual-encoder.html
- **isms & secure development lifecycle**: a minimal isms and an ssdlc that holds up in practice, built on how your teams already work. secure defaults as ci: https://cyberwitchery.com/log/secure-defaults-ci.html

## tools we maintain

- **divinate** (https://cyberwitchery.com/divinate): keeps the technical evidence behind security reviews and compliance.
- **contextual-encoder** (https://github.com/cyberwitchery/contextual-encoder): output encoding per context, for xss defense.
- **unsafe-budget** (https://github.com/cyberwitchery/unsafe-budget): limits unsafe code in rust and go projects.
- **sbom-diff** (https://github.com/cyberwitchery/sbom-diff): compares cyclonedx and spdx sboms, with licence gating in ci.

## talks and workshops

- **practical threat modelling**: lightweight, repeatable threat modelling your team can run in sprint cadence.
- **isms & ssdlc you can work with**: turn “we should do security” into a minimal isms and an ssdlc that holds up in practice.
- **secure coding workshop**: review and write security-critical code with confidence. the bugs that matter, and the patterns that prevent them.

- formats and rates: https://cyberwitchery.com/talks

## how we work

we use our own tools where they fit and work with what you already run where they don’t.

- **in the code**: we read the code and the configuration, not only the documents about them.
- **small, verifiable fixes**: changes small enough for your team to review, merge, and test.

tell us what you run and what you need, and we reply with a scope and an estimate.

rates: consulting €1,400 per day, open-source work €1,200 per day, remote delivery 20% less.
