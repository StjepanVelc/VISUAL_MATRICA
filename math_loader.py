import os

BASE = os.path.dirname(os.path.abspath(__file__))
MATH_DIR = os.path.join(BASE, "math")


def load_math_library():
    topics = {}

    for filename in os.listdir(MATH_DIR):
        if filename.endswith(".txt"):
            key = filename.replace(".txt", "")
            path = os.path.join(MATH_DIR, filename)

            with open(path, "r", encoding="utf-8") as f:
                text = f.read()

            # Format:
            # TITLE: Naziv
            # ostatak = tekst
            if text.startswith("TITLE:"):
                first_line, _, rest = text.partition("\n")
                title = first_line.replace("TITLE:", "").strip()
                body = rest.strip()
            else:
                title = key.capitalize()
                body = text

            topics[key] = (title, body)

    return topics
