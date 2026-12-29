## 8. Changelog

| Version | Date | Change | Why (pilot evidence) |
|---|---|---|---|
| 0.1 | 2026-12-17 | First draft, in English and Bangla. | - |
| 0.2 | 2026-12-18 | New rules for irony (2.9), threats and abuse (2.10) and fixed phrases (2.11). Label blocks, tie-breakers and cue list expanded; tie-breakers 4.7–4.9 added. OTHER names matched to the SemEval-2021 labels. | Not pilot evidence. 200 random comments from BANHADEX and BD-SHS, hand checks of cue words in 66,696 comments, and the SemEval and JRC132862 definitions. |
| 0.3 | 2026-12-22 | Cross-modal and modality rules (2.1), script tag (2.3), quotes judged from the post's view (2.8), abuse/threat flag (2.10), AI tools and searching not allowed (2.12), TE type, parents of the OTHER names, and the OCR correction workflow (6). | Maintainer's decisions of 2026-12-21 and 2026-12-22 (ADR 0010). |
| 0.4 | 2026-12-27 | Cross-modal only when neither text nor image shows the technique alone (2.1). The demand in FP may be implied. A group's "nature" as the reason to reject it is FP, not SM (4.1, 4.2). Calling news false is DO; saying a person or group lies is SM (4.4). "শোনা যাচ্ছে" alone gets no label (4.4). Quote rules expanded (2.8). Image guidance added (2.13). Most earlier draft rules confirmed. | Maintainer's decisions of 2026-12-27, made while writing the annotator guide. |
| 0.5 | 2026-12-29 | Cross-modal explained with a cover test and examples; two labels on the same evidence need separate marks (2.1). Irony and sarcasm defined; the rule on including emoji in the span removed (2.9). AI tools allowed for learning, never for real posts (2.12). | Maintainer's decisions; not pilot evidence. |
| 0.6 | 2026-12-29 | Label blocks shortened: comment percentages and lists of example codes removed. The rule against pasting text from other tools removed from OCR correction (6). All draft and decision marks removed. Bangla matched to the English, and the two split into separate files. Bangla Section 2.8 rewritten in clearer wording. Changelog summarised. No technique definition or tie-breaker rule changed. | Maintainer's decisions; not pilot evidence. |
| 1 (draft) | 2026-12-29 | Source moved from ODT to Markdown, with an HTML page for reading. English is authoritative if the two versions differ. Unused example codes, a leftover cue row and a repeated TE sub-type instruction removed. Reminder added to Section 4 to check for lines where both labels apply. No technique definition or tie-breaker rule changed. | Maintainer's decisions; not pilot evidence. |
| 1 (draft) | 2026-12-30 | When to tick `abuse/threat` on reported abuse and on chants that call for a death (2.10); definitions of threat, call to violence, sexual harassment and plain insult; how they differ from a persuasion technique (2.10). The definitions are our own, not from a published guideline. | Maintainer's decision; not pilot evidence. |

**Pilot rule (co-supervisor):** a technique with Krippendorff's α < 0.4 **or** fewer than 5 positives in the pilot is merged. A merge gets a **new ID**; old IDs are recorded here as "merged into X" and are never reused.

**Retired / merged IDs:** none yet

This changelog covers both the English and the Bangla file. Any change to one file must be made in the other in the same version.
