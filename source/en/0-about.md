# CampNet Propaganda Codebook

- **Version:** 1 (draft)
- **Date:** 2026-12-29
- **Status:** draft (supervisor review pending)
- **Authors:** [maintainer: @AbMehedi]
- **Based on:** SemEval-2024 Task 4 (Dimitrov et al., 2024), co-supervisor feedback Dec 2026. Definitions adapted from SemEval-2021 Task 6 (Dimitrov et al., 2021), which the 2024 paper refers to for definitions, and from the SemEval-2023 Task 3 annotation guidelines (Piskorski et al., 2023, JRC132862). Full references are in Appendix B.

# English version

## About this document

**What it is.** This codebook is the annotator reference for identifying propaganda techniques in Bangla posts, deciding when each label applies, and determining what counts as evidence. It explains the annotation rules and label distinctions; it is not a manual for operating the labeling interface.

**Two language versions.** This file is in English. The Bangla version is a separate file with the same section numbers. If the two differ, the English version is authoritative.

**Who reads what.**

| Reader | Read before starting | Keep open while working |
|---|---|---|
| Annotator | Section 1, Section 2, Section 6 (once, fully) | Section 7 decision flow, Section 3 label blocks, Section 4 when torn between two labels, Section 5 cue list |
| Adjudicator | everything | Section 4 tie-breakers, Section 8 changelog |
| Maintainer / paper | everything + Appendix B | Section 8 changelog |

**Conventions used in this document.**

- `LL`, `NC`, … are **technique IDs**. They are fixed: never renamed, never reused (Section 8).
- A tag such as (v0.4) in a section heading shows the version in which that section was added or decided.
- *(invented)* marks a **made-up example**. "ক-দল" (Party A), "খ-দল" (Party B) and "অমুক নেতা" (Leader X) are fictional. Bangla examples are followed by an English gloss in *italics*.
- Figures such as "in real comments, 9 of 10 sampled uses" come from published Bangla comment datasets, mainly BANHADEX and BD-SHS (Section 5). They describe comments, not page posts, come from one annotator, and are only indicative.
- **→** **`XX`** means "label it `XX` instead".
- "Section 4.2" means section 4.2 of this file (the Bangla file writes "Section ৪.২").
