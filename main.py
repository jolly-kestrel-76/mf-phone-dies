#!/usr/bin/env python3
"""Write one one-line joke about a phone dying at 1% to /output/entry.txt.

Thinking / discarded angles
-----------------------------
About thirty candidates were brainstormed and judged against the brief:
really about the 1% moment, instantly recognisable, an unexpected turn,
warm and self-recognising rather than mocking, and tight enough to land
in one breath.

Discarded, and why:
- "My phone died at 1% with my ticket inside, so I smiled at the gate
  like confidence was a QR code." Vivid image, but the gate/ticket setup
  needs a beat of scene-setting before the joke can start.
- "My phone hit 1% and I did CPR with a borrowed cable that only works
  at one sacred angle." Very lived-in charger detail, but it is about
  rescuing the phone, not the death itself, and "sacred angle" is a
  familiar observation rather than a reveal.
- "At 1%, I turn off Bluetooth, Wi-Fi, location, and finally my
  personality to save power." A clean list joke, but generic: it works
  at 5% or 10% just as well, so it is not specifically the last percent.
- "Phone at 1%: suddenly I'm texting like a Victorian telegram — MEET
  AT GATE. BRING CHARGER. STOP." Fun voice, but the caps-lock telegram
  bit is well-worn and there is no twist at the end.
- "At 1% I sent 'if I disappear, charger' — the most honest love letter
  I've ever written." Sweet, but it flatters the sender instead of
  catching the panic, and the turn is soft.
- "My phone died at 1% mid-'I'm almost there,' a lie it took to the
  grave for me." Charming, yet it depends on the reader supplying the
  whole "almost there" backstory.

Winner: the panic-screenshot. Everyone has frantically saved the
address / gate / code at 1% as if screenshotting were a lifeboat. The
reveal is purely logical and lands last: the rescue copy is locked
inside the very thing that just died. It is self-recognising (we have
all done exactly this, proudly), needs no setup beyond "At 1%", and
the final words carry the twist.

Output contract: exactly one line, 1-140 characters, UTF-8, no leading
or trailing whitespace, no trailing newline. The destination defaults
to /output/entry.txt and can be overridden with the ENTRY_OUTPUT
environment variable for local testing.
"""

import os
import sys
from pathlib import Path

LINE = (
    "At 1%, I proudly screenshotted the address so I wouldn't lose it, "
    "then my phone died with the screenshot safely locked inside."
)


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        raise ValueError(f"line must be 1-140 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if LINE != LINE.strip() or not LINE.strip():
        raise ValueError("line must not have surrounding whitespace")

    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Exact bytes: UTF-8, no trailing newline.
    destination.write_bytes(LINE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
