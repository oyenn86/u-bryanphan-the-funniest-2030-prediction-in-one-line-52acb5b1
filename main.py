"""Write one funny, realistic prediction about the world in 2030.

The line bets on a believable near-future slice of ordinary life:
self-driving cars are good enough to park perfectly, yet family
habits survive every upgrade. Grandma's car gets a rule-of-three
greeting -- two honks, waving wipers, and an early arrival with
soup -- so the technology is new but the announcement that she has
arrived, and brought food, is still entirely hers.
"""

import os

LINE = (
    "In 2030, self-driving cars will park perfectly, but Grandma's "
    "will still honk twice, wave its wipers, and arrive early with soup."
)


def main() -> None:
    # Gate: UTF-8 text of 1-160 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
