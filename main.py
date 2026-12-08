#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes the formula to /output/entry.txt. The gate requires UTF-8 text of
1-280 characters, so the whole formula — hook lock, caption system,
retention beat map, tool chain, applied beat by beat to the example
Short ("I Let My AI Farm a Testnet While I Slept", 30s) — is written in
a compressed telegraphic style where every token carries a setting.
"""

import os

FORMULA = (
    "HOOK0-2: frame=wallet 'Earned asleep-then panic.' Loop=total@27s. "
    "CAPS: word-by-word, Anton 88px low-third; gold=nums/verbs. "
    "MAP: 2-8:02:00;8-14:03:30, rehook:greedy;14-20:05:00;20-25 error;"
    "25-28 reveal;28-30 frame1+nextQ. TOOLS: Runway9:16, 11Labs1.1x, "
    "CapCut. Same locks daily."
)


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.encode("utf-8").decode("utf-8") == text
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
