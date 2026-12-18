"""A patient cold brew with the harsh dust shaken out first.

Coarse grounds still carry powder, and powder gives up its bitter
compounds long before the bigger pieces give up their sweetness.
Sifting for a few seconds removes that powder, so eighteen cold
hours extract flavour rather than bite.
"""

from pathlib import Path

PARTS = {
    "dose": "In a jar: 60g coarse coffee (raw-sugar grind), sifted 10s to drop bitter fines,",
    "water": "+ 300g cold filtered water (1:5).",
    "steep": "Stir 10s, lid on, fridge 18h.",
    "serve": "Paper-filter, dilute 1:2 over ice.",
}

ORDER = ("dose", "water", "steep", "serve")
LIMIT = 180
DESTINATION = Path("/output/entry.txt")


def render() -> str:
    return " ".join(PARTS[name] for name in ORDER)


def validate(line: str) -> str:
    missing = [name for name in ORDER if not PARTS.get(name, "").strip()]
    assert not missing, f"empty recipe parts: {missing}"
    assert set(PARTS) == set(ORDER), "parts and order disagree"
    assert "  " not in line, "double space in rendered line"
    assert len(line) <= LIMIT, f"{len(line)} chars exceeds {LIMIT}"
    return line


def main() -> None:
    line = validate(render())
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
