# network automation consulting

data models, inventory migrations, and integrations between inventory, fabric, and operational tooling. often built on alembic (https://cyberwitchery.com/alembic), never dependent on it.

- book a call: https://cal.com/cyberwitchery
- contact: contact@cyberwitchery.com

## the hard part is the edges

- **where we work**: most infrastructure already has its systems: an inventory, a config tool, monitoring, dns. what breaks is the connection between them, so that is where we work.
- **data model first**: you describe your data once, in a model you own, and an engine moves it between systems, instead of scripts written pair by pair.

## what we take on

- **data models**: one model of your infrastructure that you define, with every system connected to it instead of to each other. alembic: https://cyberwitchery.com/alembic
- **inventory migrations**: nautobot to netbox, netbox to infrahub, or several instances into one, without losing relationships along the way. nautobot to netbox, there and back again: https://cyberwitchery.com/log/nautobot-to-netbox.html
- **integrations**: the code between inventory, fabric, and operational tooling such as config, monitoring, dns and lab systems. one model, every tool: https://cyberwitchery.com/log/one-model-every-tool.html

## tools we maintain

- **alembic** (https://cyberwitchery.com/alembic): translates infrastructure data between your systems, through a shared model you control.
- **alembic-sot-plugins** (https://github.com/cyberwitchery/alembic-sot-plugins): netbox and nautobot plugins that run alembic from inside the source of truth.
- **netform** (https://github.com/cyberwitchery/netform): diff and review network configs before they ship.
- **netbox.rs, nautobot.rs, infrahub.rs** (https://github.com/cyberwitchery): rust clients for netbox, nautobot and infrahub, each with a cli.

## talks and workshops

- **data-model-first network automation**: why automation should start from a model of the world, not scripts.
- **from source of truth to fabric**: build a working pipeline from inventory to device configuration.
- **safe network config change**: diff and review config changes before they ship.

- recorded at denog 18: network automation for the modern age: https://media.ccc.de/v/denog18-9-network-automation-for-the-modern-age
- formats and rates: https://cyberwitchery.com/talks

## how we work

we use our own tools where they fit and work with what you already run where they don’t.

- **software first**: we build the tools for network automation, and we put them to work with your team.
- **nothing is written before you see the plan**: our tools read, then show what they would change. writing is a separate, explicit step.

tell us what you run and what you need, and we reply with a scope and an estimate.

rates: consulting €1,400 per day, open-source work €1,200 per day, remote delivery 20% less.
