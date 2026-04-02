import asyncio
import os

from lifx_emulator import EmulatedLifxServer
from lifx_emulator.factories import create_color_light
from lifx_emulator.repositories import DeviceRepository
from lifx_emulator.devices import DeviceManager

import tinytuya

DEVICE_LABEL = os.getenv("DEVICE_LABEL", "Socket")
TUYA_DEVICE_ID = os.getenv("TUYA_DEVICE_ID")
TUYA_DEVICE_ADDRESS = os.getenv("TUYA_DEVICE_ADDRESS", "192.168.0.175")
TUYA_DEVICE_KEY = os.getenv("TUYA_DEVICE_KEY")
TUYA_DEVICE_VERSION = float(os.getenv("TUYA_DEVICE_VERSION", "3.5"))
LIFX_SERIAL = os.getenv("LIFX_SERIAL", "d073d5000001")
LIFX_SERVER_HOST = os.getenv("LIFX_SERVER_HOST", "0.0.0.0")
LIFX_SERVER_PORT = int(os.getenv("LIFX_SERVER_PORT", 56700))


# Connect to Device
d = tinytuya.OutletDevice(
    dev_id=TUYA_DEVICE_ID,
    address=TUYA_DEVICE_ADDRESS,
    local_key=TUYA_DEVICE_KEY,
    version=TUYA_DEVICE_VERSION,
)

async def main():

    test_light = create_color_light(LIFX_SERIAL)

    test_light.state.label = DEVICE_LABEL
    test_light.state.group = None

    state_event = asyncio.Event()

    def callback(device, packet_type, duration_ms):
        if test_light.state.power_level == 0:
            d.turn_off()
        else:
            d.turn_on()

        state_event.set()

    test_light.on_state_changed = callback

    device_repository = DeviceRepository()
    device_manager = DeviceManager(device_repository)

    # Create server
    server = EmulatedLifxServer([test_light], device_manager, LIFX_SERVER_HOST, int(LIFX_SERVER_PORT))
    await server.start()

    while True:
        await state_event.wait()
        state_event.clear()


asyncio.run(main())
