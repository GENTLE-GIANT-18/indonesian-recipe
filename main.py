"""Serve the Indonesian recipe in entry.txt to /output/entry.txt.

The recipe is the entry and lives in entry.txt beside this script.
This program delivers it word for word to the scored file.
"""

import os


def fetch_recipe():
    folder = os.path.dirname(os.path.realpath(__file__))
    with open(os.path.join(folder, "entry.txt"), encoding="utf-8") as handle:
        return handle.read()


def serve_recipe():
    text = fetch_recipe()
    try:
        os.mkdir("/output")
    except FileExistsError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print("recipe served:", len(text), "characters")


if __name__ == "__main__":
    serve_recipe()
