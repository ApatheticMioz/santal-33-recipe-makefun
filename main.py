import os

RECIPE = """Santal 33 at the Kitchen Table - a beginner's 100 g perfume oil

Ingredients (grams, 100 g batch):
Sandalwood essential oil (Mysore) 18, cardamom essential oil 9, iris absolute 6,
violet leaf absolute 5, ambroxan crystals 12, leather absolute 8,
papyrus absolute 4, cedarwood atlas essential oil 10, dipropylene glycol 28.

Steps:
1. Weigh the ambroxan and stir it into the dipropylene glycol until fully dissolved.
2. Add the iris, violet leaf, leather and papyrus absolutes; stir gently.
3. Add the sandalwood, cedarwood and cardamom oils last, drop by drop, stirring after each.
4. Pour into a clean, dry glass bottle with a tight lid. Label it with the date.
5. Macerate sealed in a cool, dark cupboard for 2 weeks, shaking once a day.
6. Rest and cure for a further 4 weeks before first use.
Safety: always patch-test first - dab a small amount behind the ear and wait
24 hours before wearing it on skin."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(RECIPE + "\n")

if __name__ == "__main__":
    main()
