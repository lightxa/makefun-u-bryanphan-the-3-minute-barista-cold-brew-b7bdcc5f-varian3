"""Write one cold brew concentrate recipe (at most 180 characters).

Design: a strong 1:5 concentrate meant for 1:2 dilution, landing near
1:15 in the glass. The pro secret is sifting the coarse grounds for
10 seconds before brewing: the fine particles that fall through are
what over-extract first and turn a long steep muddy and bitter, so
removing them keeps an 18-hour fridge steep clean and sweet.
"""

RECIPE = (
    "In a jar: 60g coarse coffee (raw-sugar grind), sifted 10s to drop "
    "bitter fines, + 300g cold filtered water (1:5). Stir 10s, lid on, "
    "fridge 18h. Paper-filter, dilute 1:2 over ice."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180
    from pathlib import Path

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
