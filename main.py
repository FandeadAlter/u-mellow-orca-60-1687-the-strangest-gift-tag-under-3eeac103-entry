#!/usr/bin/env python3
"""Turkey Timer Escape — a one-line gift tag.

The joke is built from structured parts: a recipient, the replacement
gift, and the fate of the predecessor that heard the turkey timer.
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
    predecessor: str
    trigger: str
    fate: str

    def assemble(self) -> str:
        """Join the parts into the single finished tag line."""
        return (
            f"To {self.recipient}: {self.gift}. "
            f"{self.predecessor} {self.trigger} and {self.fate}."
        )


def build_tag() -> str:
    """Create the tag for Dad, whose cooking retired the last alarm."""
    tag = GiftTag(
        recipient="Dad",
        gift="Replacement smoke alarm",
        predecessor="The last one",
        trigger="heard the turkey timer",
        fate="fled",
    )
    return tag.assemble()


def self_check(line: str) -> None:
    """Verify the tag fits the one-line, short-text format."""
    assert "\n" not in line, "tag must be a single line"
    assert 1 <= len(line) <= 160, f"tag length {len(line)} out of range"
    assert "Dad" in line, "recipient missing"
    assert "Replacement smoke alarm" in line, "gift missing"
    assert "turkey timer" in line, "incident missing"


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
