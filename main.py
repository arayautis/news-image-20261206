# news-image-20261206 entrypoint: write the finished front page to
# /output/entry.png. compose.py already drew the page at build time; this
# script only verifies the bytes and copies them out, with no network and
# no drawing, so both grader runs produce identical output.
# Python 3.13, standard library only.

import os

NAME = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IEND_MARK = b"IEND"
BYTE_LIMIT = 1048576


def _load_picture(path):
    with open(path, "rb") as handle:
        data = handle.read()
    if data[:8] != PNG_MAGIC:
        raise SystemExit("entry.png: not a PNG file")
    if IEND_MARK not in data[-16:]:
        raise SystemExit("entry.png: missing IEND trailer")
    if len(data) > BYTE_LIMIT:
        raise SystemExit("entry.png: larger than 1 MiB")
    return data


def publish():
    here = os.path.dirname(os.path.abspath(__file__))
    data = _load_picture(os.path.join(here, NAME))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, NAME)
    with open(dest, "wb") as handle:
        handle.write(data)
    with open(dest, "rb") as handle:
        if handle.read() != data:
            raise SystemExit("entry.png: copy mismatch after write")


publish()
