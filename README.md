# The history of SEQUEL, Qi and Shen

The source of <https://shen-language.github.io/history/>: the story of Mark Tarver's three languages, and what changed in each release of Qi and Shen.

| File | Contents |
| --- | --- |
| `data/releases.toml` | One record per release |
| `content/history.md` | The story at the top of the page |
| `template/page.html` | The page's layout, styles and script, with the further reading and the source note |
| `static/` | Files copied as they are: the icons and background of the main site |
| `build.py` | Checks those and writes `_site/index.html` |

## Building

```sh
python3 build.py
```

This needs Python 3.12 or newer and git. Then open `_site/index.html`. To work offline, take the release tags from a local clone with `--archive ../original-shen-sources`.

GitHub Actions builds and deploys the page on each push to `main`, and once a day.

## Adding a release

Add a record to `data/releases.toml`, in date order:

```toml
[[release]]
language = "Shen"
version = "1.8"
date = 2011-09-27
link = "https://groups.google.com/g/qilang/c/_D04jTPte7c"
tag = "shen-1.8"
summary = "Fixed the error message of `tail`."
```

| Field | Meaning |
| --- | --- |
| `language`, `version` | `Qi` or `Shen`, and its version |
| `date` | The release date, which places it on the timeline |
| `date_text` | What to show instead when the date is not exact, such as `Mid-2005` |
| `link` | The announcement, or the best record of the release |
| `tag` | Its tag in [original-shen-sources](https://github.com/Shen-Language/original-shen-sources). Give it even if the files are missing: the page links the source once the tag exists |
| `recovered` | Where the files came from, if not from the original download, as in `from the Internet Archive` |
| `highlight` | Lists it under Highlights, for one of the reasons at the top of the file. The latest release is always there |
| `summary` | What changed. It can use `` `code` ``, `*italics*` and `[links](url)` |

The build fails on a missing or unknown field, a duplicate, a release out of date order, or an archive tag that no release names.

A `[[gap]]` marks a long pause between releases on the timeline and in the list.

## Editing the story

Cite a source with `[^name]` after the claim, and describe it on a line of its own at the end of the file: `[^name]: Author, [title](url), date`. The build numbers the sources, and fails if one is missing or never cited.

`content/history.md` starts with the opening paragraph. Each `##` heading is a language, followed by its years, and each `### year: title` an event. Besides paragraphs, an event can hold two kinds of figure, each with its caption after the opening fence:

````markdown
```chart Lines of code
SEQUEL, 1993 | over 23,000
Qi 6.1, 2005 | 6,500
```

```code The rule for applying a function
F : (A --> B);  X : A;
```
````
