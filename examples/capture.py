from __future__ import annotations

import anyio

import listentome as ltm


async def main() -> None:
    async with ltm.InputStream(samplerate=48_000, channels=1, dtype="int16") as stream:
        total = 0
        async for block in stream:
            total += len(block)
            print(f"captured {total} bytes", end="\r")
            if total >= 48_000 * 2 * 2:
                break


anyio.run(main)
