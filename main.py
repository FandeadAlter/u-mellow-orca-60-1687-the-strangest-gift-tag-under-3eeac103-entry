#!/usr/bin/env python3
"""Turkey Timer Escape — a one-line gift tag.

The tag is rendered from two independent clauses: the gift itself, and
the short incident report explaining why a replacement was needed.
Keeping the clauses separate lets each half be validated on its own
before they are joined into the finished one-liner.
"""

from dataclasses import dataclass
from pathlib import Path

MAX_LENGTH = 160


@dataclass(frozen=True)
class Incident:
    """Why the previous smoke alarm is no longer available."""

    subject: str
    heard: str
    outcome: str

    def render(self) -> str:
        """Render the incident as one plain sentence."""
        return f"{self.subject} {self.heard} and {self.outcome}."


@dataclass(frozen=True)
class Gift:
    """Who receives what, and the incident that made it necessary."""

    recipient: str
    item: str
    incident: Incident

    def headline(self) -> str:
        """Render the addressing half of the tag."""
        return f"To {self.recipient}: {self.item}."

    def render(self) -> str:
        """Join headline and incident into the single tag line."""
        return join_clauses(self.headline(), self.incident.render())


def join_clauses(*clauses: str) -> str:
    """Join clauses with single spaces, rejecting malformed clauses.

    Each clause must already be clean, single-line text ending in a
    full stop; silently trimming here would hide defects in the
    fields the clauses were rendered from.
    """
    if len(clauses) < 2:
        raise ValueError("a gift tag needs at least two clauses")
    for clause in clauses:
        if not clause or clause != clause.strip():
            raise ValueError("tag clauses must not be empty or padded")
        if "\n" in clause or "\t" in clause or "  " in clause:
            raise ValueError("tag clauses must be single-line clean text")
        if not clause.endswith(".") or clause.endswith(".."):
            raise ValueError("each tag clause must end with one full stop")
    return " ".join(clauses)


def make_gift() -> Gift:
    """Build the replacement-alarm tag for Dad."""
    return Gift(
        recipient="Dad",
        item="Replacement smoke alarm",
        incident=Incident(
            subject="The last one",
            heard="heard the turkey timer",
            outcome="fled",
        ),
    )


def require_clean_text(value: str, label: str) -> str:
    """Return value unchanged, rejecting whitespace that would break layout.

    A gift tag is printed on one line, so tabs, newlines, leading or
    trailing padding, and runs of multiple spaces are all defects even
    when the visible words are correct.
    """
    assert isinstance(value, str), f"{label} must be text"
    assert value == value.strip(), f"{label} has surrounding whitespace"
    assert value, f"{label} is empty"
    assert "\t" not in value and "\n" not in value, f"{label} spans lines"
    assert "  " not in value, f"{label} contains a double space"
    return value


def validate_clause(clause: str, label: str) -> None:
    """Check one clause is a single, properly terminated sentence."""
    require_clean_text(clause, f"{label} clause")
    assert clause.endswith("."), f"{label} clause lacks a full stop"
    assert not clause.endswith(".."), f"{label} clause has double punctuation"
    assert clause.count(".") >= 1, f"{label} clause has no sentence end"


def validate_tag(gift: Gift, line: str) -> None:
    """Verify both clauses and the assembled line before output."""
    validate_clause(gift.headline(), "headline")
    validate_clause(gift.incident.render(), "incident")
    assert "\n" not in line, "tag must be a single line"
    assert 1 <= len(line) <= MAX_LENGTH, f"tag length {len(line)} out of range"
    for required in (gift.recipient, gift.item, gift.incident.heard):
        assert required in line, f"missing from tag: {required}"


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
    gift = make_gift()
    line = gift.render()
    validate_tag(gift, line)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
