# listentome

Async-first audio I/O for Python, built on [PortAudio](https://github.com/PortAudio/portaudio).

## Installation

```bash
uv add listentome
```

You need the PortAudio library installed:

```bash
brew install portaudio        # macOS
apt install libportaudio2     # Debian/Ubuntu
```

## Record

`InputStream` is an async context manager and an async iterator. Each iteration yields one block of raw audio bytes.

```python
import anyio

import listentome as ltm


async def main() -> None:
    async with ltm.InputStream(samplerate=48_000, channels=1) as stream:
        async for block in stream:
            print(f"got {len(block)} bytes")


anyio.run(main)
```

Blocks are `float32` samples by default. Pass `dtype="int16"` (or `int32`, `int8`, `uint8`) to change the sample format.

!!! warning "Backpressure is explicit"
    If your consumer falls behind, the oldest blocks are dropped. Pass `on_overflow="raise"` to get an
    `Overflow` exception instead, and `max_buffered_blocks` to size the buffer.

## Play

`OutputStream.write()` returns once the audio has been consumed by the device.

```python
import anyio

import listentome as ltm


async def main() -> None:
    silence = bytes(48_000 * 4)
    async with ltm.OutputStream(samplerate=48_000, channels=1) as stream:
        await stream.write(silence)


anyio.run(main)
```

## Duplex

`DuplexStream` captures and plays through the same device pair - `read()` for capture, `write()` for playback.

```python
import anyio

import listentome as ltm


async def main() -> None:
    async with ltm.DuplexStream(samplerate=48_000, channels=1) as stream:
        async for block in stream:
            await stream.write(block)


anyio.run(main)
```

## Devices

There is no global default state. Query devices explicitly and pass an index to the stream.

```python
import listentome as ltm

for device in ltm.devices():
    print(device.index, device.name, device.max_input_channels, device.max_output_channels)
```

`ltm.default_input()` and `ltm.default_output()` return the system defaults, or `None` when no device exists.

## Sync facade

For scripts that do not need an event loop:

```python
import listentome as ltm

data = ltm.record(2.0, samplerate=48_000, channels=1)
ltm.play(data, samplerate=48_000, channels=1)
```

These run the async streams on an internal `anyio` portal, so there is a single implementation underneath.

## Testing without hardware

Every stream accepts a `backend` argument satisfying the `Backend` protocol. Inject a fake backend in tests to
drive streams without any audio device - see `tests/fake_backend.py` for a reference implementation.

## NumPy

NumPy is optional. Install `listentome[numpy]` and convert blocks at the edges:

```python
import listentome as ltm
from listentome.numpy import from_array, to_array

block = ltm.record(1.0, samplerate=48_000, channels=2)
array = to_array(block, channels=2, dtype="float32")
ltm.play(from_array(array * 0.5, dtype="float32"), samplerate=48_000, channels=2)
```
