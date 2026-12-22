import os

ENTRY = """Golden Hour, a J'adore-inspired 30 ml spray (about 13% oils)
Fragrance oils for the named notes, FCF bergamot if possible. One dropper, 79 drops in all.
Base: musk 8 drops, vanilla 5, cedar 3, blackberry 3.
Heart: jasmine 9, lily-of-the-valley 6, rose 5, freesia 4, orchid 3, plum 3, tuberose 2, violet 1 (both low: they shout).
Top: mandarin 6, pear 5, bergamot 5, magnolia 5, melon 3, peach 3.
Count the base into a clean 30 ml spray bottle and swirl. Add the heart, swirl, then the top, and fill to the 30 ml line with perfumer's alcohol (about 26 ml). Cap, shake 20 seconds, label with the date.
Rest 3 weeks in a dark cupboard, shaking every few days, until the alcohol edge softens and jasmine settles into the musk: one scent, not fruit over flowers.
Patch test: one spray inside the elbow, wait 24 hours, skip it if skin itches or reddens. Keep off broken skin.
"""


def write_to(folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.append("/output")
    targets.append(os.path.join(os.getcwd(), "output"))
    for folder in targets:
        try:
            write_to(folder)
        except OSError:
            pass


if __name__ == "__main__":
    main()
