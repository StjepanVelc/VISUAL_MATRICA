import os

BASE = os.path.dirname(os.path.abspath(__file__))
ADV_MATH_DIR = os.path.join(BASE, "advanced_math")


def load_advanced_math():
    topics = {}
    if not os.path.exists(ADV_MATH_DIR):
        return topics

    for filename in os.listdir(ADV_MATH_DIR):
        if filename.endswith(".txt"):
            path = os.path.join(ADV_MATH_DIR, filename)

            with open(path, "r", encoding="utf-8") as f:
                lines = f.read().splitlines()

            title = lines[0].replace("NASLOV:", "").strip()
            body = "\n".join(lines[1:]).strip()

            key = filename.replace(".txt", "")
            topics[key] = (title, body)

    return topics
