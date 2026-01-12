import os


def load_basics():
    BASE = os.path.dirname(os.path.abspath(__file__))
    basics_dir = os.path.join(BASE, "basics")

    topics = {}
    if not os.path.exists(basics_dir):
        return topics

    for filename in os.listdir(basics_dir):
        if filename.endswith(".txt"):
            key = filename[:-4]
            path = os.path.join(basics_dir, filename)

            try:
                with open(path, "r", encoding="utf-8") as f:
                    lines = f.read().splitlines()
                    title = lines[0].replace("NASLOV:", "").strip()
                    body = "\n".join(line for line in lines[1:] if line.strip())
                    topics[key] = (title, body)
            except:
                continue
    return topics
