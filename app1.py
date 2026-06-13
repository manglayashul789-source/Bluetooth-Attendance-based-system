import asyncio
from bleak import BleakScanner


async def main():
    print("scanning all near by bluetooth devices...")
    device=await BleakScanner.discover()
    for d in device:
        print(f"{d.name}-{d.address}")
asyncio.run(main())