"""Midnight Pantry Rescue Recipe Cards entry."""

import os

ENTRY = """Midnight Peanut-Chili Noodles (serves 1, 12 min)
Ingredients: 85g instant noodles, 120g canned chickpeas (drained), 30g peanut butter, 15ml soy sauce, 10ml rice vinegar or lime juice, 5g sugar, 5ml chili oil, 2g garlic powder, 60ml hot noodle water, 10g roasted peanuts or sesame seeds.
Method:
1. Pat chickpeas dry; fry in 10ml oil over medium-high 6-7 min, shaking, until crisp; salt lightly.
2. Boil noodles 2 min (1 min less than packet); reserve 60ml water, drain.
3. Whisk peanut butter, soy, vinegar, sugar, chili oil, garlic powder and hot water into a glossy sauce (6:3:2:1 peanut:soy:vinegar:sugar).
4. Toss noodles in sauce 30 sec over low heat until coated and shiny; fold in half the chickpeas.
5. Bowl, top with the rest, peanuts and extra chili oil.
Pro tip: Add hot water a spoon at a time - sauce should pour like cream, not paste; acid last keeps it bright, not flat."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
