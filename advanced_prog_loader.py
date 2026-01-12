import os


def load_advanced_programming():
    BASE = os.path.dirname(os.path.abspath(__file__))
    adv_dir = os.path.join(BASE, "advanced_prog")

    topics = {}
    if not os.path.exists(adv_dir):
        return topics

    for filename in os.listdir(adv_dir):
        if filename.endswith(".txt"):
            key = filename[:-4]
            path = os.path.join(adv_dir, filename)

            try:
                with open(path, "r", encoding="utf-8") as f:
                    lines = f.read().splitlines()
                    title = lines[0].replace("NASLOV:", "").strip()
                    body = "\n".join(line for line in lines[1:] if line.strip())
                    topics[key] = (title, body)
            except:
                continue

    return topics
