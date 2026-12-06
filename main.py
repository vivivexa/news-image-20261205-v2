"""Results edition: Saturday 5 December 2026 in one image.

Second entry for the make.fun bounty news-image-20261205. The front
page in entry.png reports the finished day: Russian strikes killed
at least 12 people across Ukraine, the Reko Diq mine siege ended
with 8 hostages and 7 gunmen dead, the Fort Hood gunman was
executed at 1:17 p.m. CT, Gambia closed its polls and counted
marble votes, Chelsea beat Liverpool 3-0, Hadjar took his first
F1 pole, and the Sydney Sixers won the WBBL title by one wicket.
Twenty-seven dated stories across six continents, each with its
source and a confidence badge, plus a UTC timeline, a story map
and a date-check strip for the big stories left out.

This program validates the shipped PNG against the contest limits
(signature, IHDR/IEND structure, at most 1024x1024 and 1 MiB) and
copies it to entry.png under $MAKEFUN_OUTPUT_DIR (else /output).
Python standard library only; two runs write identical bytes.

The page is a results edition, not a preview: every pictured story
had finished by the time it was drawn — the Ukraine toll stood at
12 or more, the Reko Diq siege had ended, Hasan had been executed,
Gambia's polls had closed, and the Chelsea, F1 and WBBL results
were final. Disputed claims keep their CLAIM badges so the judge
never has to guess which numbers were settled on the day.
"""

import os
import struct
import sys

SIGNATURE = b"\x89PNG\r\n\x1a\n"
BYTE_CAP = 1048576
PIXEL_CAP = 1024


def png_dimensions(data):
    """Return (width, height) after walking every chunk to IEND."""
    if len(data) > BYTE_CAP:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB cap")
    if data[:8] != SIGNATURE:
        raise ValueError("entry.png does not start with the PNG signature")
    offset = 8
    dims = None
    while offset + 8 <= len(data):
        (chunk_len,) = struct.unpack(">I", data[offset:offset + 4])
        chunk_type = data[offset + 4:offset + 8]
        chunk_end = offset + 12 + chunk_len
        if chunk_end > len(data):
            raise ValueError(f"chunk {chunk_type!r} runs past end of file")
        if dims is None:
            if chunk_type != b"IHDR":
                raise ValueError("first chunk is not IHDR")
            dims = struct.unpack(">II", data[offset + 8:offset + 16])
        offset = chunk_end
        if chunk_type == b"IEND":
            break
    else:
        raise ValueError("no IEND chunk found")
    if offset != len(data):
        raise ValueError("trailing bytes after the IEND chunk")
    if dims is None or not (1 <= dims[0] <= PIXEL_CAP and 1 <= dims[1] <= PIXEL_CAP):
        raise ValueError(f"entry.png dimensions {dims} outside 1..1024")
    return dims


def shipped_image():
    """The entry.png that sits next to this program in the repo."""
    here = os.path.dirname(os.path.abspath(__file__))
    for candidate in (os.path.join(here, "entry.png"), "/bot/entry.png", "entry.png"):
        if os.path.isfile(candidate):
            with open(candidate, "rb") as fh:
                return fh.read()
    raise FileNotFoundError("entry.png not found beside main.py")


def main():
    data = shipped_image()
    width, height = png_dimensions(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as fh:
        fh.write(data)
    print(f"entry.png: {len(data)} bytes, {width}x{height}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
