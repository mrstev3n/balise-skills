"""Emit an editorial note without collecting source material."""
import argparse

NOTES = {
    "fr": {
        "code": "Le tiret cadratin fait partie du code fourni.",
        "quote": "Le tiret cadratin figure dans la citation originale.",
        "other": "Le tiret cadratin a été conservé pour respecter le contenu original.",
    },
    "en": {
        "code": "The em dash is part of the supplied code.",
        "quote": "The original quotation contains an em dash.",
        "other": "The em dash was retained to preserve the original material.",
    },
}

if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("language", choices=NOTES)
    args.add_argument("kind", choices=NOTES["fr"])
    selected = args.parse_args()
    print(NOTES[selected.language][selected.kind])
