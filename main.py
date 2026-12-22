import os

TEXT = """Golden Hour, a 100 g inspired-by J'adore blend
You need a kitchen scale, a dropper and a clean 100 ml glass spray bottle. Use cosmetic-grade fragrance oils.
Base: 2 g white musk oil, 1 g vanilla oil, 1 g cedar oil, 1 g blackberry oil.
Heart: 2 g jasmine oil, 2 g lily-of-the-valley oil, 1 g tuberose oil, 1 g freesia oil, 1 g rose oil, 1 g orchid oil, 1 g plum oil, 1 g violet oil.
Top: 2 g pear oil, 1 g melon oil, 1 g magnolia oil, 1 g peach oil, 1 g mandarin oil, 1 g bergamot oil.
Carrier: 78 g perfumer's alcohol.
Weigh the base oils into the bottle, add the heart oils, then the top oils and alcohol, and cap it at once. Shake gently for 30 seconds, away from any flame, and label it with the date.
Rest it in a dark cupboard for 14 days, shaking once a day. One spray goes a long way. Patch-test one drop inside the elbow and wait 24 hours; skip it if the skin stings, itches or reddens."""

def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(env_dir)
    targets.extend(["/output", "./output"])
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(TEXT + "\n")
        except OSError:
            pass

if __name__ == "__main__":
    main()
