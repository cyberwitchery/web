# the data model at the centre

we build software around an explicit model of the system it works on. files, tools and reports are outputs of that model, and can be replaced without changing it.

## pair by pair, or through a model

- **pair by pair**: six systems that need the same data are fifteen connections. each one is a script that knows two tools, and is rewritten when either changes.
- **through a model**: with a model in the middle, they are six. you describe your data once, in a model you own, and each system connects to it instead of to the others.

## where we use it

- **network automation**: a fabric shows up as an inventory, device configuration, monitoring targets, a dns zone, a lab topology, and diagrams. alembic (https://cyberwitchery.com/alembic) keeps one model and treats those files as its outputs. one model, every tool: https://cyberwitchery.com/log/one-model-every-tool.html
- **security evidence**: divinate keeps what your platforms report about how software is developed and released as a dated record, and checks the rules you write against it. divinate: https://cyberwitchery.com/divinate
- **compilers**: a compiler has many inputs and many outputs, and the representation between them holds it together. metacarp, our compiler for carp, is also used as a library behind long-lived sessions for editors and notebooks. all the way down: metacarp: https://cyberwitchery.com/papers.html

## what an explicit model allows

- **checked before anything moves**: types and relationships are validated in the model, before any system is touched.
- **changes arrive as a plan**: the model is compared with each destination. you read the difference, and applying it is a separate step.
- **the source can change**: in our test fabric, nine files come out of one model, and they are byte-identical whether it was read from netbox or from infrahub.

## when it is worth it

the individual tools are all fine, and not every problem needs a model.

- **worth it**: when systems are long-lived, when several tools work on the same data, or when a wrong change is expensive.
- **not worth it**: for a one-off load into a single system, a script or a csv import is less machinery.

- network automation consulting: https://cyberwitchery.com/network-automation.md
- alembic compared: https://cyberwitchery.com/alembic-compared
- talks & workshops: https://cyberwitchery.com/talks.md
- book a call: https://cal.com/cyberwitchery
- contact: contact@cyberwitchery.com
