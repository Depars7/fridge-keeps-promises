"""Five stars, filed from floor level, ice cube pending."""

import os
import pathlib

_STARS = "★★★★★"
_BODY = (
    "He drops an ice cube at 9 p.m., I sprint from dead sleep, "
    "it slides under the fridge. The fridge keeps its promises."
)


def _publish() -> None:
    _spot = pathlib.Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    _spot.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(_spot, 0o755)
    except OSError:
        pass
    _review = _spot.joinpath("entry.txt")
    _review.write_text(_STARS + " " + _BODY, encoding="utf-8")
    os.chmod(_review, 0o644)


_publish()
