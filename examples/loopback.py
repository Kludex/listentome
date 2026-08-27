from __future__ import annotations

import anyio

import listentome as ltm


async def main() -> None:
    async with ltm.DuplexStream(samplerate=48_000, channels=1) as stream:
        print("loopback running for 5 seconds; speak into the microphone")
        with anyio.move_on_after(5):
            async for block in stream:
                await stream.write(block)


anyio.run(main)
