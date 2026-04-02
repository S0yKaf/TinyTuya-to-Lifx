
# TinyTuya to Lifx

A small script that makes a Tuya-compatible device appear as a LIFX device, allowing you to control it via the LIFX LAN protocol.

Recommended app:<br/>
[LIFX Tools](https://play.google.com/store/apps/details?id=de.jeisfeld.lifx.app)

I got my hands on a little IoT wall socket switch, but all my smart lights are LIFX. I didn't want to install yet another app and I also did not like the idea of having to do a round trip to the cloud to turn on a light switch.

So, behold this little hacked together piece of code and hopefully it's simple enough for you to extended it if needed.


## Setup Instructions

First, configure tinytuya to get your device's local key:

You will need to  run the tinytuya setup wizard: https://github.com/jasonacox/tinytuya?tab=readme-ov-file#setup-wizard---getting-local-keys

There are a lot of steps.

## Configuration

Set the following environment variables before running:

```bash

# What the emulated device will be visible as.
export DEVICE_LABEL="Socket"

# use python -m tinytuya scan to get these
export TUYA_DEVICE_ADDRESS="192.168.x.x"
export TUYA_DEVICE_ID="your-device-id"
export TUYA_DEVICE_KEY="your-local-key"
export TUYA_DEVICE_VERSION="3.5"

# Don't worry about this.
export LIFX_SERIAL="d073d5000001"

export LIFX_SERVER_HOST="0.0.0.0"
export LIFX_SERVER_PORT="56700"
```

## Running It

Install the deps with your package manager of choice.

```bash
uv sync
uv run emulator.py
```

There is also a systemd unit file provided. you'll need to modify it slightly but it's pretty self explanatory.


## Thanks

[mclarkk](https://github.com/mclarkk) - For the great [lifxlan](https://github.com/mclarkk/lifxlan) library.

[Djelibeybi](https://github.com/Djelibeybi) - For already having gone through the trouble of emulating a Lifx Device.
