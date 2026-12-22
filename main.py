#!/usr/bin/env python3
"""Turkey Witness Protection — a one-line gift tag.

The joke is built from structured parts: a recipient, the replacement
gift, and the year of the incident that made the replacement necessary.
Assembling the tag from those parts keeps the wording exact and makes
the self-checks below meaningful.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class GiftTag:
    """The pieces of a gift tag that carries a family history."""

    recipient: str
    gift: str
    incident_year: int
    predecessor_fate: str
    incident: str

    def assemble(self) -> str:
        """Join the parts into the single finished tag line."""
        return (
            f"To {self.recipient}: A new {self.gift}. "
            f"The old one {self.predecessor_fate} "
            f"after your {self.incident_year} {self.incident}."
        )


def build_tag() -> str:
    """Create the tag for Dad, whose cooking retired the last alarm."""
    tag = GiftTag(
        recipient="Dad",
        gift="smoke alarm",
        incident_year=2019,
        predecessor_fate="filed for witness protection",
        incident="turkey",
    )
    return tag.assemble()


def self_check(line: str) -> None:
    """Verify the tag fits the one-line, short-text format."""
    assert "\n" not in line, "tag must be a single line"
    assert 1 <= len(line) <= 160, f"tag length {len(line)} out of range"
    assert "Dad" in line, "recipient missing"
    assert "smoke alarm" in line, "gift missing"
    assert "2019" in line, "incident year missing"


def write_entry(line: str) -> Path:
    """Write the tag to /output/entry.txt, falling back to ./entry.txt."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line + "\n", encoding="utf-8")
        return target
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(line + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    line = build_tag()
    self_check(line)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
