"""Screen a short public-facing offer for empty shopping sequences, offline."""
import re
import sys

VERBS = set("""
browse discover explore find pick select choose order shop buy purchase enjoy
parcourez découvrez explorez trouvez choisissez sélectionnez commandez achetez profitez
parcourir découvrir explorer trouver choisir sélectionner commander acheter
""".split())


def check(source):
    # Suggest review only. Never edit the source or infer the intent of a slogan.
    parts = re.split(r"[,.;:!?/|>→•\n]+|\s+(?:and|then|et|puis)\s+", source.casefold())
    hits = []
    run = []
    for part in parts + ["end"]:
        words = re.findall(r"[^\W\d_]+", part)
        if not words:
            continue
        if len(words) == 1 and words[0] in VERBS:
            run.append(words[0])
        else:
            if len(run) >= 2:
                hits.append(" / ".join(run))
            run = []
    return hits


if __name__ == "__main__":
    matches = check(sys.stdin.read())
    if matches:
        print("Review:", *matches)
        print("Remove this sequence and its heading. Start with the first priced item. Keep only if required wording or a real dependency.")
    else:
        print("No bare shopping sequence detected. Check for paraphrases manually.")
