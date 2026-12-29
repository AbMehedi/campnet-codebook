## 1. Purpose and labelling unit

**Purpose.** CampNet records **which persuasion (propaganda) techniques** a post uses and **where the evidence for each technique is**. A persuasion technique is a rhetorical or psychological device used to influence what the audience believes or does, as in the SemEval inventories. We label **how** a post tries to persuade. We do **not** judge whether its claims are true, and we do not judge whether its stance is right.

**Labelling unit.**

- **Unit = one post:** the post text + all images in the post + the corrected text inside those images (see Section 6).
- **Multi-label:** a post can have several techniques.
- **Evidence rule:** a post gets a technique **only if** at least one piece of evidence is marked for that technique. No evidence, no label.
- **Post labels = union:** the post's labels are the union of the labels on all its evidence.
- **NONE:** `NONE` is not a technique, so it needs no evidence. It can never be combined with another label.
