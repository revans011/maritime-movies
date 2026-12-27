# Maritime Movies

A curated catalogue of maritime films and series, stored as one JSON file and meant to be uploaded to an AI chatbot and queried. There is no app, build or test suite: the data is the product.

## Rule 1: always ask before changing the movie file

**Never change `maritime_films.json` without checking with me first, every time.**

- Before any edit, show me the exact change: the full new entry, or old and new values for each field. Then wait for my explicit yes.
- A yes covers only the change shown. It does not carry over to later edits, even small ones such as typos or formatting.
- This applies however the file would be changed: editing tools, scripts, or shell commands.
- Reading and analysing the file is always fine. Put drafts in the chat, not in the file.

## Files

- `maritime_films.json`: the catalogue, a single array of film records
- `quality_control/maritime_films_enriched_schema.json`: the JSON Schema. It is the authority on structure; if the template below disagrees with it, tell me
- `quality_control/` (other files): output of the July 2026 IMDb/TMDB enrichment, including the review queue. Treat as a historical record
- `index.md`: landing page. Use relative links with no leading slash
- `docs/`: scope, caveats, to-do list, books, contributors. `docs/ai_template.md` is an older Markdown prompt; don't use it for JSON entries
- `old/`, `imdb-datasets/`: local only, not in git. Don't edit `old/` or use it as current data
- `TMDB_API_TOKEN.rtf`: a secret. Never print, copy or commit it

`maritime_films.json` is 4.5 MB. Don't read it whole; query it with Python or `jq`. The IMDb files are hundreds of MB each, so stream them.

## Template for a new entry

Every key is required, in this order. Leave unknown values as `null` or `[]`.

```json
{
  "id": "film-title-1943",
  "title": "Film Title",
  "original_title": null,
  "year": 1943,
  "release_date": null,
  "release_date_notes": null,
  "film_type": "Feature film",
  "runtime_minutes": null,
  "countries": [],
  "languages": [],
  "studios": [],
  "directors": [],
  "writers": [],
  "cast": [
    {
      "actor": "Actor Name",
      "character": "Character Name",
      "original_text": "Actor Name as Character Name"
    }
  ],
  "genres": [],
  "historical_periods": [],
  "historical_figures": [],
  "maritime_categories": [],
  "maritime_topics": [],
  "vessels": [
    {
      "name": "Vessel Name",
      "type": null,
      "fictional": null,
      "original_text": null
    }
  ],
  "bodies_of_water": [],
  "ports_and_locations": [],
  "maritime_occupations": [],
  "based_on": {
    "type": null,
    "title": null,
    "author": null
  },
  "music": {
    "composers": [],
    "songs_or_themes": [],
    "notes": []
  },
  "awards": [
    {
      "organization": null,
      "ceremony": null,
      "year": null,
      "category": null,
      "recipient": null,
      "result": "Nominated",
      "original_text": null
    }
  ],
  "watch_links": [
    {
      "url": "https://example.com/watch",
      "platform": null,
      "notes": null
    }
  ],
  "maritime_connections": null,
  "reflection": null,
  "review_notes": [],
  "legacy_record": {},
  "enrichment": {
    "status": null,
    "processed_at": null,
    "match": {},
    "sources": [],
    "field_provenance": {},
    "changes": [],
    "conflicts": [],
    "review_notes": []
  }
}
```

Replace the sample objects in `cast`, `vessels`, `awards` and `watch_links`, or use `[]` if there is nothing to record.

### Field rules

- `id`: lowercase title and year, joined with hyphens; must be unique
- `release_date`: `YYYY-MM-DD` or `null`. Put partial dates, or details such as country, in `release_date_notes`
- `awards[].result`: `Won`, `Nominated`, `Finalist`, `Honored` or `null`
- `maritime_categories`: only these values:
  Naval warfare, Merchant shipping, Fishing, Whaling, Piracy, Exploration, Ocean voyage, Ocean survival, Shipwreck, Maritime disaster, Yachting and recreation, Maritime labor, Immigration and passage, Coastal community, Lighthouse and lifesaving, Submarine operations, Offshore industry, River and inland navigation, Maritime law and crime, Colonization and imperial expansion, Marine science and conservation, Mutiny, Slavery, Other maritime subject
- `film_type`, `genres`, `historical_periods`, `maritime_topics`, `maritime_occupations`: reuse values already in the catalogue where one fits (for example `Science Fiction`, not `Sci-Fi`)
- `legacy_record` and `enrichment`: leave empty as shown for new entries, and don't edit them in existing ones

## Adding a film

1. Search for the title, original title and alternate titles, to avoid duplicates. Remakes and different films with the same title are fine.
2. Check that it fits `docs/what_is_a_maritime_movie.md`. If it's borderline, ask me.
3. Look the facts up and tell me the sources. Never guess: leave unknowns empty and say which ones.
4. Show me the complete entry and wait for my yes (Rule 1).
5. Append it to the end of the array. Don't re-sort or reformat other records.

## Reflections

- `reflection` is for my own opinions. Never rewrite one or invent a view for me.
- If I ask you to draft one, add `"Reflection is AI-generated"` to `review_notes`.

## After an approved edit

- Keep the formatting: UTF-8, 2-space indent, accented characters unescaped, newline at end of file. In Python: `json.dumps(data, indent=2, ensure_ascii=False) + "\n"`
- Check that the file parses, ids are unique, the record matches the schema, and the record count is as expected.
- Check that `git diff` shows only the approved change, and tell me the result.

## Git

- Approved films go straight to `main`: once I say yes to a film entry (Rule 1) and the checks above pass, commit it and push to `main`. No branch or second confirmation is needed.
- For all other changes, commit or push only when I ask, and use a branch rather than `main`.
