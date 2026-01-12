import os

BASE = os.path.dirname(os.path.abspath(__file__))
LESSON_DIR = os.path.join(BASE, "lessons")


def load_lessons():
    lessons = {}

    for filename in os.listdir(LESSON_DIR):
        if filename.endswith(".txt"):
            key = filename.replace(".txt", "")
            path = os.path.join(LESSON_DIR, filename)

            with open(path, "r", encoding="utf-8") as f:
                text = f.read()

            # Podijeli prvi red kao naslov, ostalo kao tekst
            if text.startswith("NASLOV:"):
                first_line, _, rest = text.partition("\n")
                title = first_line.replace("NASLOV:", "").strip()
                body = rest.strip()
            else:
                title = key.capitalize()
                body = text

            lessons[key] = (title, body)

    return lessons
