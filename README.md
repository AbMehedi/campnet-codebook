# CampNet codebook

A guide for labelling propaganda techniques in Bangla social media posts, in both text and images.
It is available in English and Bangla.

**Read it here: https://abmehedi.github.io/campnet-codebook/**

> Version 1, draft. Supervisor review is pending, so the rules may still change.

## What is in it

- **Learn:** the purpose and the general rules.
- **Label a post:** each technique, with its tie-breakers and rules beside it.
- **Fix image text:** how to correct the machine-read text of an image.
- **Join us:** how to apply as an annotator.
- **About:** definitions for the paper, changelog, glossary and references.

The labels are based on SemEval-2024 Task 4. The full references are in
[`source/en/B-references.md`](source/en/B-references.md).

## Changing the codebook

The text is in [`source/en`](source/en) and [`source/bn`](source/bn). Edit the Markdown, not
`index.html`, and make the same change in both languages. If they differ, the English version is
authoritative. Then rebuild the page (Python 3, no other packages needed):

```sh
python3 build.py
```

Never add real posts, comments or images: use invented examples only.
