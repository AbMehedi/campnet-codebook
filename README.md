# CampNet codebook

A guide for labelling propaganda techniques in Bangla social media posts, in both text and images.
It is available in English and Bangla.

**Read it here: https://abmehedi.github.io/campnet-codebook/**

> Version 1, draft. Supervisor review is pending, so the rules may still change.

## What is in it

- **Learn:** the purpose and the general rules.
- **Label a post:** start from what you are unsure about. Each technique has its tie-breakers and rules beside it.
- **Compare two labels:** one page for every pair, with both definitions and what the codebook says.
- **Fix image text:** how to correct the machine-read text of an image.
- **Join us:** how to apply as an annotator.
- **About:** definitions for the paper, glossary and references.

The labels are based on SemEval-2024 Task 4. The full references are in
[`source/en/B-references.md`](source/en/B-references.md).

## Changing the codebook

The text is in [`source/en`](source/en) and [`source/bn`](source/bn). Edit the Markdown there, and
make the same change in both languages. If they differ, the English version is authoritative.

`make_pages.py` arranges that text into pages, and [Zensical](https://zensical.org/) builds the site:

```sh
pip install -r requirements.txt
python3 make_pages.py
zensical build -f zensical.en.toml --clean
zensical build -f zensical.bn.toml --clean
python3 -m http.server -d site        # then open http://localhost:8000
```

The layout is in [`web`](web): the settings, the stylesheet and a small script. `docs/`, `site/` and
the two `zensical.*.toml` files are written by these commands, so never edit them.

Every push to `main` builds and publishes the site. This needs **Settings → Pages → Source** set to
**GitHub Actions**.

Never add real posts, comments or images: use invented examples only.
