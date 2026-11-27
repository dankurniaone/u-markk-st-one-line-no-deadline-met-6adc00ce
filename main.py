#!/usr/bin/env python3
"""One Line, No Deadline Met — make.fun entry.

Writes one single-line joke giving an excuse for a missed deadline
to /output/entry.txt (1-200 chars, UTF-8, single sentence).

Tournament (specificity / surprise / freshness, 1-5 each):
  1. "I missed the deadline because my calendar sent the reminder to
     my 2019 self, and he read it, nodded, and did absolutely
     nothing." (128) — 4/4/4 = 12
  2. "I finished it on time. Then my laptop updated, the file moved
     itself into a folder called 'Final_FINAL_v3_REAL', and I have
     been negotiating with it ever since." (146) — 5/4/4 = 13
  3. WINNER "My deadline missed me first: it moved to Friday, then to
     Monday, then it stopped answering my emails, so I assumed we
     were done." (128) — 4/5/5 = 14. Two beats: the deadline moves
     Fri -> Mon (concrete scene), then it ghosts me and I assume we
     are done (power reversal — the deadline missed me, not the
     other way round). Sounds like a person cornered, fresh angle.
  4. "The deadline was in my calendar as 'optional', right under
     'dentist' and 'call mum', and I have now missed all three in
     the same week, consistently." (141) — 4/3/4 = 11
  5. "I was three minutes from submitting when the Wi-Fi died, came
     back, and asked me to update my password, which expired in
     2019, like my will to finish this." (151) — 4/3/3 = 10
  6. "I did not miss the deadline. I submitted it to the you from
     last Tuesday, and he approved it twice, in writing, then went
     on holiday." (127) — 5/5/3 = 13
  7. "The file was ready at 8:58. Then my printer printed it, read
     it back to me, and asked for a raise before it would let go."
     (113) — 4/4/3 = 11

Only the winner is emitted. Stdlib only, no network, deterministic.
"""

import os

EXCUSE = (
    "My deadline missed me first: it moved to Friday, then to Monday, "
    "then it stopped answering my emails, so I assumed we were done."
)


def main() -> None:
    text = EXCUSE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"excuse is {len(text)} chars, must be 1-200")
    if "\n" in text or "\r" in text:
        raise SystemExit("excuse must be a single line")
    if text != text.strip() or not text:
        raise SystemExit("excuse must not be blank or padded")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
