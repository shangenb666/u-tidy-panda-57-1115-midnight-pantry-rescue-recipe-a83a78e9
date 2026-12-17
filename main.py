"""Midnight pantry recipe entry: writes the entry text to /output/entry.txt."""

ENTRY = """MIDNIGHT GARLIC-CHILI NOODLES (1 bowl, 12 minutes)
Ingredients: 100g spaghetti, 15g oil, 10g sliced garlic, 3g chili flakes, 15g soy sauce, 5g sugar, 5g rice vinegar, 30g frozen peas, 1 egg (50g), 2g sesame oil.
Ratio: noodles:soy:sugar:vinegar = 100:15:5:5; sauce tastes salty-sweet-sour before noodles go in.
Method:
0:00 Boil 300g water; cook noodles 1 minute under packet time. Save 60g noodle water, drain.
Meanwhile fry egg in 5g oil, 2 minutes, sunny side up. Check: edges crisp, yolk runny.
Same pan, low heat: 10g oil, garlic, chili, 60 seconds, until pale gold, never brown.
Add soy, sugar, vinegar, 60g noodle water; simmer 30 seconds until glossy.
Add noodles and peas; toss 90 seconds until strands shine, no sauce pools.
Bowl, top with egg, drizzle sesame oil; break yolk over noodles.
Pro tip: those 60g starchy water make the sauce cling; without it, sauce slides off and tastes harsh."""


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
