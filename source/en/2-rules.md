## 2. General rules

### 2.1 Evidence

- **Text evidence:** select a span in the post text **or** in the corrected image text.
- **Visual evidence:** draw a box on the image. Boxes are only for what is *shown* (people, symbols, colours, scenes). If the technique is in *text written inside the image*, select a span in the corrected image text instead of drawing a box.
- **Cross-modal (set per label):** tick `cross-modal` only when the technique needs the text **and** the image together. To check, cover the image and read only the text. Then cover the text and look only at the image. If either one alone already shows the technique, do not tick, even when the two support each other.
- **A span and a box do not always mean cross-modal.** Invented examples. Not cross-modal: the caption says "He steals public money" and the drawing shows him stuffing public money into his pocket. Each one shows the attack alone, so mark both but do not tick. Cross-modal: the caption says "Meet our new minister" and the picture shows only a snake. The attack appears only when you see both, so mark both and tick.
- **What a cross-modal label needs:** at least one text span **and** at least one image box, both with that label. The span can be in the post text or in the corrected image text. Image text is text, so caption + image text alone is not cross-modal.
- **Two labels on the same evidence:** if only one of them is cross-modal, make separate marks for each label. Tick `cross-modal` only on the marks of the cross-modal label.
- **You do not choose the modality.** Scripts work out from your marks where the evidence is: `post_text`, `image_text` or `image`. Scripts cannot work out whether a label is cross-modal. They take that from your tick.
- **Do not judge coordination.** You do not decide whether posts are coordinated across pages; scripts measure that separately.

### 2.2 Mark the smallest span

- Mark the **smallest span that shows the technique**, not the whole post.
- Extend a span only if each added word makes the technique clearer. Some techniques (e.g. `DO`, `OTHER: Whataboutism`) need a whole sentence; then take the whole sentence. (follows Piskorski et al., 2023)
- One span may carry more than one technique. When two techniques compete for the same span, apply Section 4.
- A run of labels or loaded words with nothing else between them ("অভদ্র অকর্মা বেহায়া …", "স্যালুট স্যালুট স্যালুট") is **one span**, not one span per word.
- For `LL`, mark the loaded word itself. Include the word it describes only when the two form a fixed idiom ("প্রহসনের নির্বাচন" *farce election*, "ডুগডুগির তালে নাচা" *to dance to the monkey-man's drum*).

### 2.3 Banglish, transliterated and mixed script

- Label Banglish (e.g. *"ki joghonno kaj"*; *"what a disgusting act"*, invented), transliterated and mixed-script text **exactly like Bangla**.
- Set the post's **script tag** (required). It describes **all** the text you read: post text + corrected image text.

| Value | Use it when | Example *(invented)* |
|---|---|---|
| bangla_script | Bangla in Bangla letters; a few English words inside stay here | "আজকের update দেখুন" *(see today's update)* |
| latin_bangla | Banglish: Bangla written in Latin letters (transliterated) | "ajker khobor dekhun" *(see today's news)* |
| english | English only | "See today's news" |
| mixed | more than one of the above each carries a substantial part of the text | Bangla caption, and an image full of English text |
| no_text | no text in the post or in any of its images | a picture with no caption and no writing |


### 2.4 When you are unsure

- If you cannot decide, label your **best guess** **and** tick `Unsure`, with a short note (which two labels you hesitated between, and why).
- **Never skip a post.**

### 2.5 Judge the post, not the topic

- A post about a sensitive subject (politics, religion, 1971, the border) is not propaganda by itself. Label a technique only if the post uses one.
- Your own agreement or disagreement with the post must not affect the labels.

### 2.6 Do not use outside knowledge

- Do not use outside knowledge to decide whether a claim is true. Label **how** the post persuades.

### 2.7 Image text that is still wrong

- If the corrected image text is still wrong, tick `OCR error`. **Do not fix it during annotation.**

### 2.8 Quoted, reported and attributed speech (v0.4)

#### Whose perspective should you label?

**Label from the post's perspective, not automatically from the quoted speaker's perspective.**

CampNet records the persuasion techniques that the post itself uses to influence its audience. A quoted speaker may use a persuasion technique, but that technique does not automatically belong to the post. The annotator must decide whether the post adopts the quoted statement, challenges it, or simply reports it.

**Ask:** Is the post using the quoted statement as part of its own message, or is it only telling readers what someone else said?

#### Rules

1. **Neutral reporting: do not transfer the speaker's technique to the post.**

   When a post simply reports or attributes another person's words, without supporting, promoting, or opposing them, do not assign the speaker's technique to the post. Label any separate technique that the post itself uses. If the post uses no technique, assign `NONE`.
2. **Endorsement or promotion: label the adopted technique.**

   When the post clearly adopts, supports, or promotes the quoted statement as its own message, label the technique expressed in the quote. Evidence of adoption may include explicit agreement, praise, a call to share or act, or accompanying wording that presents the statement as true or justified. Reporting words that present the quote as true also count, for example "ক-দলের আসল চেহারা ফাঁস করলেন অমুক নেতা" *(Leader X exposed Party A's true face)*. A quote's presence alone is not evidence of endorsement.
3. **Criticism or rejection: label the post's response, not the quoted technique.**

   When the post challenges, rejects, corrects, or mocks the quoted statement, do not assign the quoted speaker's technique to the post. Label the post's own words or imagery if they use a technique.
4. **Mention, not use.**

   When a post repeats another person's loaded or persuasive words only to discuss, question, explain, or analyse them, those words are not evidence that the post uses that technique. Label only the technique used by the post itself, if any.
5. **Quotes inside images.**

   Text inside an image is part of the post. Read it together with the caption, attribution, and visual presentation.
   - A plain news card that clearly attributes a statement and reports it without taking a position is neutral reporting.
   - If the post clearly presents the statement as its own message, apply the endorsement rule above.
   - If there is no caption, do not assume endorsement merely because the image is dramatic, colourful, or visually striking. Look for clear evidence that the post adopts or promotes the statement.
   - If the image itself independently uses a visual persuasion technique, label that technique separately when its definition is met. For example, consider `TE` when the visual treatment transfers qualities to a target or is used to evoke strong emotion.
6. **Unclear position.**

   Do not assume that a post endorses a statement simply because it contains the statement. If you cannot confidently decide whether the post adopts or merely reports it, make your best judgement, tick `Unsure`, and add a short note (Section 2.4).

#### Evidence marking

- When the post adopts a quoted technique, mark the relevant quoted words as a text span.
- When the quote appears inside an image, select the corresponding words in the corrected image text; do not draw a box around the words.
- Draw a separate image box only when a visible element in the image is itself evidence for a visual technique.
- A caption and text inside an image are both text. Their presence together does not make a label `cross-modal`. Use `cross-modal` only when the technique requires both a text span and a visual image box (Section 2.1).

#### Examples (all invented)

Suppose an image contains the statement:

> "ক-দল দেশ বিক্রি করে দিয়েছে" - অমুক নেতা *("Party A has sold out the country" - Leader X)*

| Caption or presentation | Annotation |
|---|---|
| "একদম সত্যি কথা! শেয়ার করুন।" *(Absolutely true! Share this.)* | The post endorses the statement: label `SM` on the quoted words. |
| "ক-দলের আসল চেহারা ফাঁস করলেন অমুক নেতা।" *(Leader X exposed Party A's true face.)* | The wording presents the statement as true, so the post endorses it: label `SM` on the quoted words. |
| "অমুক বিশেষজ্ঞ বলেছেন, তাই এটাই সত্যি।" *(Expert X said it, so it is true.)*, with the statement attributed to that expert | The post endorses the statement: label `SM` on the quoted words. The speaker's status is given as the proof: label `OTHER: Appeal to authority` on the caption. |
| "গতকালের সমাবেশে অমুক নেতার বক্তব্য।" *(Leader X's statement at yesterday's rally.)* | Neutral reporting: `NONE`, if no other technique is present. |
| "এই অভিযোগের কোনো ভিত্তি নেই।" *(There is no basis for this allegation.)* | Do not label the quoted `SM`. Assess the post's own wording independently. |
| "এই দালালের কথা কেউ বিশ্বাস করবেন না।" *(Nobody should believe this stooge.)* | Do not label the quoted `SM`. The post's own word "দালালের" is a label: `NC`. |
| No caption; a plain news card clearly attributes the statement to Leader X. | Neutral reporting: `NONE`, if no other technique is present. |
| No caption; the statement is presented without attribution as the post's own claim. | Treat it as the post's own message and label the technique expressed in the claim. |
| The quote is reported neutrally, but the image independently uses a clear emotional or symbolic treatment. | Do not transfer the quote's technique to the post. Label `TE` only if the image itself meets the `TE` definition. |

**Remember:** A technique in a quoted statement is not automatically a technique used by the post. Label what the post itself communicates and uses to persuade. This rule does not judge whether the quoted claim is true.

### 2.9 Irony and sarcasm (v0.2)

- **Irony and sarcasm are not standalone propaganda techniques.** They are rhetorical devices or modes of expression. Annotators should identify and label the propaganda technique that the expression serves (following Piskorski et al., 2023).
- **Irony:** An expression in which the intended meaning contrasts with or differs from its literal meaning. It may be used to expose contradictions, criticise situations, or communicate an implied judgement.
- **Sarcasm:** A form of ironic expression used to ridicule, mock, or convey contempt or criticism. It often involves expressing something that appears positive but is intended negatively.
- **Praise used to mock** ("বাহ, কী মহান নিয়ম!"; *"Wow, what a great rule!"*) → `LL`, with a negative charge.
- **A mocking label** ("চেতনাবাজ") → `NC`.
- **Mock doubt about a claim** → `DO`.
- **A stock phrase used ironically** ("... সোনার বাংলাদেশ!"; *"Golden Bangladesh!"*, following a list of failures) → `LL`.

#### Annotation principle

Annotate the underlying propaganda technique, not the presence of irony or sarcasm itself. Irony and sarcasm are contextual rhetorical devices that help interpret the intended meaning and determine the appropriate technique label.

### 2.10 Threats, calls to violence and abuse (v0.4)

- A threat, a call to violence, sexual harassment or a plain insult is **not a persuasion technique by itself**.
- Label the techniques the post *also* uses: a label inside the insult → `NC`; a stand-alone chant such as "ওর ফাঁসি চাই" → `OTHER: Slogans` (Section 4.9).
- If the post uses no technique, label `NONE`. Do **not** use `OTHER` for threats or abuse.
- Tick `abuse/threat` on these posts so they can be filtered later. It is a flag, not a technique: with no technique in the post, also tick `NONE`.
- **Reported abuse:** if the post only reports someone else's threat or insult neutrally, do not tick `abuse/threat` (compare Section 2.8). Tick it if the post supports the threat or insult, or adds its own.
- **Chants that call for a death:** tick `abuse/threat` on a chant such as "ওর ফাঁসি চাই" *(we want them hanged)*, and also label it `OTHER: Slogans`. If the post only reports the chant neutrally, do not tick.

#### What each word means

| Term | Definition | Example (invented) |
|---|---|---|
| Threat | Says or implies that the writer or their side will harm a person or group. | "রাস্তায় বের হলে তোর হাত-পা ভেঙে দেব।" *(If you step outside, we will break your arms and legs.)* |
| Call to violence | Urges others to harm a person or group, or demands their death. | "ওদের যেখানে পাবেন, সেখানেই পেটান।" *(Beat them wherever you find them.)* |
| Sexual harassment | Sexual insults, unwanted sexual remarks or sexual threats aimed at a person or group. | A sexual remark about a woman's body under her photo. |
| Plain insult | Abusive or degrading words aimed at a person or group. If the insult is also a label, label it `NC` too. | "তুই একটা গাধা।" *(You are a donkey.)* → tick, and `NC` on "গাধা" |

Not enough for a tick by itself:

- criticism, even if harsh: "এই সিদ্ধান্ত ভুল, মন্ত্রী ব্যর্থ।" *(This decision is wrong; the minister has failed.)*
- a warning in which nobody threatens harm: "এই চুক্তি হলে দেশ শেষ।" *(If this deal goes through, the country is finished.)* Check `FP` instead.
- a demand for legal action: "দোষীদের বিচার চাই।" *(We want the guilty put on trial.)*

#### How this differs from a persuasion technique

A persuasion technique is **how** a post tries to change what readers think or do. A threat, insult or harassment is **harmful content** aimed at someone. A post can have one, both or neither, so check them separately.

| Example (invented) | Technique | `abuse/threat` |
|---|---|---|
| "ওরা এলে দেশ শেষ, ওদের ভোট দেবেন না।" *(If they come, the country is finished; do not vote for them.)* | `FP` | no |
| "কাল তোর বাড়ি এসে তোকে মারব।" *(Tomorrow I will come to your house and beat you.)* | `NONE` | tick |
| "এই দালালদের যেখানে পাবেন, পেটান।" *(Beat these stooges wherever you find them.)* | `NC` on "দালালদের" | tick |
| "আজ বিকেল ৫টায় মাঠে খেলা আছে।" *(There is a match on the field at 5 p.m. today.)* | `NONE` | no |

`FP` and a threat are easy to mix up. `FP` warns the **reader** of a danger, to win support. A threat says that the writer or their side will harm the **target**.

### 2.11 Fixed phrases are not evidence (v0.4)

- Do not mark a word as evidence when it is part of a **fixed phrase** that the writer did not choose for effect:
  - religious honorifics and formulas: মহান আল্লাহ, মহানবী, "আল্লাহ হেদায়েত দান করুন";
  - official titles and awards: বীরশ্রেষ্ঠ, বীর মুক্তিযোদ্ধা, বঙ্গবীর;
  - conventional names of events and days: মহান মুক্তিযুদ্ধ, মহান বিজয় দিবস, পিলখানা ট্রাজেডি;
  - names of films, books, songs, pages or parties (a film called তাণ্ডব *rampage*);
  - literal uses: ঐতিহাসিক *(historic)* for an old building or place.
- The same phrase **is** evidence when it is used ironically (Section 2.9) or bent into a label.
- In real comments, about 59% of all uses of মহান were religious honorifics.

### 2.12 Use of AI tools and external search (v0.3)

- **You may use AI tools to learn.** For example, use them to understand a propaganda technique, review a definition, study annotation guidelines or clarify an unfamiliar concept. Use only general questions or invented examples.
- **Do not use them on the posts you annotate.** Never use ChatGPT, Gemini, other AI tools, translation apps or web search to read, translate, interpret or label an actual post or image.
- **Never share the data.** Do not upload, paste or share any post, image, caption or other annotation material from the dataset with an AI tool, a translation service or any other outside service. Retyping or describing a post counts as sharing it.
- **AI output is only a reference.** What an AI tool says about a technique or an invented example may be wrong. Never treat a label it suggests as correct or final. If it disagrees with this codebook, follow the codebook.
- **Every final label must be your own.** Base it on your own examination, understanding and judgement of the post, following this codebook.

#### Why this matters

The purpose of annotation is to capture human judgement and interpretation. AI suggestions can be incorrect, misleading or inconsistent with this project's definitions. You must decide for yourself whether a technique is present and which label fits.

### 2.13 Visual evidence: how to read and mark an image

Use this section whenever a post contains one or more images. It explains how to interpret visual evidence; it is not a guide to operating the labeling interface.

**Start with the whole image.** Look at the complete image before focusing on individual details. Notice the people, groups, objects, symbols, setting, background, colours, visual arrangement, cropping, overlays and any visible edits. Then consider the image alongside the post text and corrected image text. Do not use outside information to fill in missing context.

**Look for the image's persuasive function, not just its contents.** A flag, religious symbol, weapon, uniform, handcuff, crying person, crowd, fire, blood, dramatic colour or close-up is not automatically propaganda. Ask what the image is doing in this post: is it attaching a positive or negative quality to a target, presenting a threat, appealing to group identity, making an accusation, or stirring strong emotion? If the visual element is merely present and has no clear persuasive role, do not label it on that basis alone.

**Mark the visual evidence.** Draw a box around the smallest visual area that clearly supports the label. If the meaning depends on a relationship between two or more elements (for example, a person shown beside a symbol), include the elements needed to make that relationship clear. Do not include unrelated background just to make the box larger. If the evidence is the overall composition and cannot be represented by a smaller region, a larger box may be appropriate.

**Text inside an image is still text.** If the technique is carried by words printed in the image, select the relevant span in the corrected image text; do not use an image box as a substitute. If the non-text visual arrangement also contributes evidence for the same technique, mark that visual evidence separately. Caption text and text printed inside an image are both text; their combination alone is not `cross-modal`. Use `cross-modal` only when at least one text span and at least one non-text visual element are both needed to understand the technique.

**Use the following label-specific guidance.** These are visual cues, not automatic rules. Apply the full definition and the tie-breakers before assigning a label.

| Label | What to look for in the image | What is not enough by itself |
|---|---|---|
| `TE`: `transfer` | A person, group or idea is visually associated with a symbol or scene so that the symbol's or scene's positive or negative qualities are transferred to that target. Mark the target and the symbol/scene needed to show the association. | A flag, religious symbol, colour filter or historical monument appearing in the image without a clear association or persuasive purpose. |
| `TE`: `strong emotion` | A scene or visual treatment is used to evoke a strong feeling (such as grief, disgust, pride or outrage) and influence the audience. Mark the part of the image that carries that emotional force. | A photograph that happens to show sadness, injury or a dramatic event when the post uses it in a neutral, documentary way. |
| SM | The image itself makes or implies a negative claim about a person's or group's honesty, moral character or reputation (for example, a clearly accusatory montage presenting someone as a criminal). Mark the visual elements that create the accusation or insinuation. | A neutral photograph of an arrest, court, investigation, money or handcuffs. The presence of these objects does not establish an accusation by itself. |
| FP | The image presents a person, group or alternative as a danger, or visually supports a fear- or prejudice-based argument for accepting or rejecting an idea or action. Mark the depicted threat and the group or target it is attached to, where visible. | Fire, weapons, blood or a frightening scene without a clear fear-based message or persuasive direction. |
| FW | A group symbol, shared history or identity is used to appeal to the audience's group pride, loyalty or interests in support of a visible message, demand or action. Mark the relevant symbol and the visual part that connects it to the appeal. | A national flag, map, monument or religious symbol used only as decoration or in a neutral greeting. |
| `LL`, `NC`, `DO`, `EM` | These are text-based in the current inventory. When their evidence appears as words inside an image, mark the words in the corrected image text. | A visual mood, colour or object without the required wording. Do not create a text-based label from visual impression alone. |
| OTHER | Use the visual evidence only when the selected SemEval technique genuinely operates through the image. Follow the definition of the named technique. | Choosing `OTHER` simply because an image looks persuasive or dramatic. |

**Image-only posts.** A caption is not required for every image-based technique. Label a technique when the image itself clearly performs that technique under its definition. Do not infer a hidden message from the subject matter alone. If the technique becomes clear only when the image is read together with the post text, mark both forms of evidence and use `cross-modal` for that label.

**Posts with several images.** Review every image. Mark evidence on the image where it appears; do not assume that one image represents the others. The post-level labels are the union of the labels supported by evidence across the post, as stated in Section 1.

**When the visual meaning is unclear.** Do not guess what a symbol, person or scene refers to. Use the best-supported interpretation, tick `Unsure` and briefly explain the uncertainty. If no technique is supported by visible evidence, do not assign one just because the image is political, religious, emotional or controversial.
