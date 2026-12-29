#!/usr/bin/env python3
"""Generate maritime_films_chatbot.json from maritime_films.json.

The chatbot version is a smaller copy of the catalogue for uploading to an AI
chatbot. Never edit it by hand: edit maritime_films.json, then run

    python3 scripts/make_chatbot_version.py

This script only reads maritime_films.json; it never changes it.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "maritime_films.json"
OUTPUT = ROOT / "maritime_films_chatbot.json"

# Record-keeping fields that readers don't need.
DROPPED_FIELDS = {"legacy_record", "enrichment", "review_notes"}


def is_empty(value):
    return value is None or value == "" or value == [] or value == {}


def remove_empty(value):
    """Remove null and empty values at every level. Keeps false and 0."""
    if isinstance(value, dict):
        cleaned = {key: remove_empty(item) for key, item in value.items()}
        return {key: item for key, item in cleaned.items() if not is_empty(item)}
    if isinstance(value, list):
        cleaned = [remove_empty(item) for item in value]
        return [item for item in cleaned if not is_empty(item)]
    return value


def cast_line(member):
    """Turn a cast entry into one line, such as 'Paul Lukas as Jack Pethurst'."""
    if member["original_text"]:
        return member["original_text"]
    if member["actor"] and member["character"]:
        return f"{member['actor']} as {member['character']}"
    return member["actor"] or member["character"]


def cast_lines(cast):
    """List the cast, skipping name-only repeats of actors who also have a character."""
    with_character = {m["actor"] for m in cast if m["actor"] and m["character"]}
    return [
        cast_line(member)
        for member in cast
        if member["character"] or cast_line(member) not in with_character
    ]


def simplify(film):
    slim = {key: value for key, value in film.items() if key not in DROPPED_FIELDS}
    slim["cast"] = cast_lines(film["cast"])
    original, title = film["original_title"], film["title"]
    if original and title and original.casefold() == title.casefold():
        del slim["original_title"]
    return remove_empty(slim)


def main():
    films = json.loads(SOURCE.read_text(encoding="utf-8"))
    # One film per line keeps the file small and makes git diffs readable.
    lines = [
        json.dumps(simplify(film), ensure_ascii=False, separators=(",", ":"))
        for film in films
    ]
    text = "[\n" + ",\n".join(lines) + "\n]\n"
    OUTPUT.write_text(text, encoding="utf-8")
    print(f"Wrote {len(films)} films ({len(text):,} characters) to {OUTPUT.name}")


if __name__ == "__main__":
    main()
