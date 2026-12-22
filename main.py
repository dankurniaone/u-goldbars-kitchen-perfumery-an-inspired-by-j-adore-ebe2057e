import os

RECIPE = """Golden Pear, inspired by J'adore (not Dior's formula): one 100ml bottle. Fragrance oil per note; 1g scale, 3 glass cups, spoon, funnel, spray bottle. Tare each cup.
Top: pear 1g, melon 1g, magnolia 1g, peach 1g, mandarin 1g, bergamot 1g.
Heart: jasmine 2g, lily-of-the-valley 1g, tuberose 1g, freesia 1g, rose 1g, orchid 1g, plum 1g, violet 1g.
Base: musk 2g, vanilla 1g, cedar 1g, blackberry 1g, plus 80g perfumer's alcohol. 20g oils to 80g alcohol is a wearable eau de parfum; jasmine and musk lead, tuberose, violet and blackberry only tint it.
Stir the base, then stir in the heart a spoon at a time. Add the top last, pour in the alcohol, shake 30 seconds and funnel into the bottle.
Seal, label and rest it in a dark cupboard 4 weeks, shaking every few days. Patch test before wearing: dab inside one elbow, wait 24 hours, and skip it if skin itches or reddens. Keep from eyes and flames."""


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))
    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(RECIPE)
        except OSError:
            continue


if __name__ == "__main__":
    main()
