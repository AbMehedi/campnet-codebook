## 6. Image-text (OCR) correction rules

Correction is **mandatory** and happens **before** annotation. Each image is corrected by one annotator. In the pilot the maintainer checks every correction, and all three annotators then label the same checked text.

**OCR correction process**

- The coordinator prepares the OCR text before annotation. Compare it with the original image and correct it so that it matches the image.
- **Method** (required on every image):
  - `Machine text was correct (no change)`: you changed nothing.
  - `Edited the machine text`: you fixed some of it.
  - `Retyped from scratch`: you replaced the machine text by typing the full text again. Do this when fixing would take longer than typing, for example when most lines are wrong or in the wrong order.
- The machine text is kept on record either way.

**Rules for the text**

- **Goal:** make the text match the image **exactly**: what is written, not what was meant.
- **Do not fix the poster's own spelling or grammar mistakes.** Fix only OCR errors (places where the OCR misread what the image shows).
- **Line breaks:** break lines where the image breaks lines.
- **Reading order:** top to bottom, left to right.
  - Columns: finish the first column completely, then the next.
  - Speech bubbles / separate text boxes: in top-to-bottom, left-to-right order; each bubble or box on a new line, with one blank line between boxes.
- **Mixed script:** type Bangla in Bangla script and English in English; type Banglish as written (Roman letters). Type numbers in the digits the image uses (Bangla or English).
- **Unreadable parts:** type `[unclear]` (English letters, square brackets) in place of each unreadable word or stretch. **No guessing.**
- **What to skip and what to keep:**
  - Skip: watermarks, page logos or page names, timestamps, UI text in screenshots (Like / Share / Comment buttons, battery, phone clock).
  - Keep: the *content* of a screenshot (the text of a screenshotted post, a news headline).
- **Image with no text:** leave the text field empty and tick `No text in this image`.
- **Unicode:** type with a normal Bangla keyboard (Avro / OpenBangla). Write in Unicode Bangla.
