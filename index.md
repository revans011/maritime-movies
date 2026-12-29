

# Welcome to Maritime Movies

This site contains the following document:

- [The Maritime Movie Catalog <-- this is why you are here](maritime_films.json)

- [What is a Maritime Movie?](docs/what_is_a_maritime_movie.md)
- [Books about Maritime Movies](docs/books_about_movies.md)
- [Contributors](docs/contributors.md)
- [A to-do list for the catalog](docs/to-do_list.md)
- [Caveats](docs/caveats.md)

## How to use the catalog with a chatbot

1. Download [maritime_films_chatbot.json](maritime_films_chatbot.json), a smaller version of the catalog made for chatbots, and upload it to a chatbot that can run code on files. Turn on web search if it is available.
2. Paste in the starter prompt below and send it.
3. Check the number of films it reports (317 as of December 2026). If the number is wrong, the chatbot has not read the whole file.
4. Ask your questions.

### Starter prompt

```text
This file is a catalogue of maritime films in JSON. Use code to load and
search the whole file; don't rely on excerpts. First tell me how many films
it contains.

Start with the catalogue for every question. Many fields are incomplete, so
also search `maritime_connections` and `reflection`. Empty fields have been
left out, so a missing field means "not recorded", not "no".

Where the catalogue has gaps, fill them from your own knowledge or a web
search. Mark each added fact with [added], and give a source if you looked it
up. If you aren't sure of something, say so rather than guess. If outside
information disagrees with the catalogue, show both.

You may suggest nautical or maritime films that aren't in the catalogue. For
example, the film "Jaws" by Steven Spielberg is a maritime film in part
because Quint is a commercial fisherman. However, "A River Runs Through It",
by Robert Redford, is not a maritime or nautical film, even though it involves
fish. Often, there is a commercial or military aspect to maritime films, but
not always. List these suggestions separately under "Not in the catalogue",
and don't include them in any counts.

The `reflection` field is the catalogue author's opinion, so attribute it to
the author.
```

Facts marked [added] come from the chatbot, not the catalogue, so check anything important.

Email me with comments, broken links, etc. RICHARDEVA.23@SUNYMARITIME.EDU
