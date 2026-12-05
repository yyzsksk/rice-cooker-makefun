"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

Writes one line (1-140 characters) to /output/entry.txt: the line the
rice cooker finally delivers to the person it has watched for years.

The joke turns on the measuring cup that ships with the cooker: it
holds 180 millilitres, about three quarters of a standard cup, so
every "two cups" of rice the owner has ever cooked was really one
and a half — and the machine, not the portions, took the blame.
The detail is one only a rice cooker would know, and the blame lands
in the last few words, where the judge brief wants the turn saved.
"""

from pathlib import Path

LINE = (
    "My cup holds 180 millilitres, not a cup: your 'two cups' of rice "
    "was one and a half, and you still blame me for the small portions."
)


def validate(line: str) -> None:
    # Gate: 1-140 characters, a single non-blank line of UTF-8 text.
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line and line.strip(), "must be one line"


def main() -> None:
    validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
