"""One original funny line about daily life with AI assistants.

Candidates sparred for humor, recognition, and freshness:
- Losing arguments to an assistant that apologizes for being right.
- An assistant that knows everything yet asks "anything else?"
- Asking an assistant to soften an email and getting a declaration of war.
The email line won: a familiar request, a recognisable phrase, and an
unexpected escalation, all landing in a single reading.
"""

import os

LINE = (
    "I asked my AI assistant to make my email sound less angry; "
    "it added 'per my last email' and I declared war before lunch."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)


if __name__ == "__main__":
    main()
