"""One-Star Earth: An Alien's Verdict.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

Pure standard library only; deterministic output.
"""

import os

REVIEW = (
    "The brochure promised breathable air, and technically it delivered \u2014 "
    "I have not drawn a full breath since landing. "
    "The minibar charged me for water, and at checkout they wished me a "
    "safe journey home, as if leaving were a favour \u2014 one star."
)


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(f"wrote {len(REVIEW)} characters to {out_path}")


if __name__ == "__main__":
    main()
