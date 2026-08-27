from __future__ import annotations

import math
import struct

import anyio

import listentome as ltm


def sine(frequency: float, seconds: float, samplerate: int) -> bytes:
    samples = (math.sin(2 * math.pi * frequency * n / samplerate) * 0.3 for n in range(int(seconds * samplerate)))
    return b"".join(struct.pack("<f", s) for s in samples)


async def main() -> None:
    async with ltm.OutputStream(samplerate=48_000, channels=1) as stream:
        await stream.write(sine(440.0, 1.0, 48_000))


anyio.run(main)
