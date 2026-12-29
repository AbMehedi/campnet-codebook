## Appendix A. Glossary

| Term | এই codebook-এ meaning |
|---|---|
| Post | একটা Facebook post: তার text, সব ছবি আর ছবির ভেতরের corrected text। এটাই labelling unit। |
| Technique | Section ৩-এর ১০টি label-এর একটা (৮টি technique + `OTHER` + `NONE`)। |
| Evidence | কোনো label-এর পক্ষে আপনি যা mark করেন: একটা text span বা একটা image box। |
| Span | Post-এর text বা corrected image text থেকে select করা একটা অংশ। |
| Box | Visual evidence mark করতে ছবির ওপর আঁকা rectangle। |
| Corrected image text | ছবির OCR output, Section ৬-এর নিয়মে হাতে correct করার পরে। |
| Cross-modal | এমন label, যার technique শুধু text আর ছবি একসঙ্গে পড়লেই বোঝা যায়। প্রতিটি label-এ আলাদা tick। |
| Modality | Label-এর evidence কোথায় আছে: post text, image text না ছবিতে। Script সেটা mark দেখে বের করে, annotator বাছেন না। Cross-modal আলাদা বিষয়: সেটা আসে annotator-এর tick থেকে। |
| Script tag | প্রতিটি post-এর tag; পুরো text কোন লিপিতে লেখা, তা জানায়: `bangla_script`, `latin_bangla`, `english`, `mixed`, `no_text`। |
| Unsure | যে label নিয়ে আপনি confident নন, তার flag (সঙ্গে note)। |
| Coarse level | Ethos / Pathos / Logos। Label থেকে বের করা হয়, reporting-এ ব্যবহার হয়। |
| বানানো example (invented) | Real post-এর বদলে এই codebook-এ দেওয়া কাল্পনিক sentence বা ছবির description। |
| Adjudication | Annotator-দের মধ্যে মতভেদ মিটিয়ে final label ঠিক করা। এটা script-এ হয়, Label Studio-তে নয়। |
| Fixed phrase | এমন phrase, যা writer effect তৈরির জন্য বেছে নেননি (সম্মানসূচক শব্দ, title, event-এর নাম, দোয়ার পরিচিত বাক্য)। Evidence নয় (Section ২.১১)। |
| Charge (আবেগের দিক) | একটা LL span positive, negative না ironic। প্রথম pilot-এ record করা হয় না। |
| Head test | Loaded শব্দটা কাকে বা কী describe করছে, সেই প্রশ্ন: event, কাজ বা জিনিস হলে LL; person বা group হলে NC। |

Reference: ইংরেজি file-এর Appendix B দেখুন।
