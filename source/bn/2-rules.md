## ২. General rules

### ২.১ Evidence

- **Text evidence:** post-এর text থেকে **অথবা** ছবির corrected text থেকে একটা span select করুন।
- **Visual evidence:** ছবির ওপর একটা box আঁকুন। Box শুধু ছবিতে যা *দেখানো* হয়েছে তার জন্য (মানুষ, symbol, colour, scene)। Technique-টা যদি *ছবির ভেতরের লেখায়* থাকে, তাহলে box না এঁকে corrected image text-এ span select করুন।
- **Cross-modal (প্রতিটি label-এর জন্য আলাদা):** `cross-modal` tick দিন শুধু তখন, যখন technique-টা বুঝতে text **এবং** ছবি দুটোই একসঙ্গে লাগে। Check করার উপায়: প্রথমে ছবিটা ঢেকে শুধু text পড়ুন। তারপর text ঢেকে শুধু ছবিটা দেখুন। যেকোনো একটা থেকেই technique-টা বোঝা গেলে tick দেবেন না, এমনকি text আর ছবি একে অন্যকে support করলেও না।
- **Span আর box দুটোই আছে মানেই cross-modal নয়।** দুটো বানানো example দেখুন। Cross-modal নয়: caption-এ লেখা "উনি জনগণের টাকা চুরি করেন", আর ছবিতে তিনি জনগণের টাকা পকেটে ভরছেন। Text আর ছবি, দুটোই আলাদাভাবে attack-টা দেখাচ্ছে। তাই দুটোই mark করুন, কিন্তু tick দেবেন না। Cross-modal: caption-এ লেখা "আমাদের নতুন মন্ত্রীকে চিনে নিন", আর ছবিতে শুধু একটা সাপ। Attack-টা ধরা পড়ে শুধু দুটো একসঙ্গে দেখলে। তাই দুটোই mark করুন, tick-ও দিন।
- **Cross-modal label-এ যা থাকতেই হবে:** ওই label-এর অন্তত একটা text span **এবং** অন্তত একটা image box। Span-টা post-এর text-এ হতে পারে, corrected image text-এও হতে পারে। ছবির ভেতরের লেখাও text, তাই শুধু caption + ছবির লেখা মিলে cross-modal হয় না।
- **একই evidence-এ দুটো label হলে:** দুটোর মধ্যে শুধু একটা cross-modal হলে প্রতিটি label-এর জন্য আলাদা mark করুন। তারপর শুধু cross-modal label-টার mark-গুলোতে `cross-modal` tick দিন।
- **Modality আপনাকে বাছতে হবে না।** Evidence কোথায় আছে (`post_text`, `image_text` না `image`), সেটা script আপনার mark দেখেই বের করে নেয়। কিন্তু label-টা cross-modal কি না, script তা নিজে বুঝতে পারে না। সেটা নেয় আপনার tick থেকে।
- **Coordination judge করবেন না।** কয়েকটা page মিলে coordinated ভাবে post দিচ্ছে কি না, সেটা আপনার ঠিক করার বিষয় নয়। Script সেটা আলাদাভাবে মাপে।

### ২.২ সবচেয়ে ছোট span mark করুন

- যতটুকুতে technique-টা বোঝা যায়, **সবচেয়ে ছোট সেই span** mark করুন, পুরো post নয়।
- Span বড় করবেন শুধু তখন, যখন প্রতিটি বাড়তি শব্দ technique-টাকে আরও clear করে। কিছু technique-এ (যেমন `DO`, `OTHER: Whataboutism`) পুরো sentence লাগে; তখন পুরো sentence-ই নিন। (Piskorski et al., 2023 অনুসারে)
- একটা span-এ একাধিক technique থাকতে পারে। একই span নিয়ে দুটো technique-এর মধ্যে দ্বিধা হলে Section ৪-এর নিয়ম দেখুন।
- পরপর কয়েকটা label বা loaded শব্দ থাকলে, আর মাঝে অন্য কিছু না থাকলে ("অভদ্র অকর্মা বেহায়া …", "স্যালুট স্যালুট স্যালুট"), সব মিলিয়ে **একটা span**। প্রতিটি শব্দের জন্য আলাদা span নয়।
- `LL`-এর বেলায় শুধু loaded শব্দটাই mark করুন। শব্দটা যাকে describe করছে, সেটাও নেবেন শুধু তখন, যখন দুটো মিলে একটা fixed idiom হয় ("প্রহসনের নির্বাচন", "ডুগডুগির তালে নাচা")।

### ২.৩ Banglish, transliterated ও mixed script

- Banglish (যেমন *"ki joghonno kaj"*, বানানো example), transliterated বা mixed-script লেখা **ঠিক বাংলার মতোই** label করুন।
- প্রতিটি post-এ **script tag** দিন (required)। আপনি যত text পড়েছেন, এটা তার **সবটার** জন্য: post-এর text + corrected image text।

| Value | কখন দেবেন | Example *(বানানো)* |
|---|---|---|
| bangla_script | বাংলা অক্ষরে লেখা বাংলা; ভেতরে দু-একটা English শব্দ থাকলেও এটাই | "আজকের update দেখুন" |
| latin_bangla | Banglish: English অক্ষরে লেখা বাংলা (transliterated) | "ajker khobor dekhun" |
| english | শুধু English | "See today's news" |
| mixed | ওপরের একাধিক ধরন আছে, আর প্রতিটিই text-এর বড় একটা অংশ জুড়ে | বাংলা caption, আর ছবি ভর্তি English text |
| no_text | Post-এ বা তার কোনো ছবিতে কোনো text নেই | শুধু একটা ছবি, caption নেই, ভেতরে কোনো লেখাও নেই |


### ২.৪ Sure না হলে (Unsure)

- Decide করতে না পারলে আপনার **best guess** দিয়ে label করুন, **আর সঙ্গে** `Unsure` tick দিন। ছোট একটা note-ও লিখুন: কোন দুটো label-এর মধ্যে দ্বিধা ছিল, আর কেন।
- **কোনো post কখনো skip করবেন না।**

### ২.৫ Topic নয়, post-টাকে judge করুন

- Post-টা sensitive topic নিয়ে (politics, religion, ১৯৭১, border), শুধু এ কারণে সেটা propaganda হয়ে যায় না। Post-টা সত্যিই কোনো technique ব্যবহার করলে তবেই label দিন।
- Post-এর সঙ্গে আপনি নিজে agree করেন কি না, label-এ যেন তার কোনো ছাপ না পড়ে।

### ২.৬ Outside knowledge ব্যবহার করবেন না

- Claim-টা সত্য কি না, তা ঠিক করতে outside knowledge ব্যবহার করবেন না। Post-টা **কীভাবে** persuade করছে, সেটাই label করুন।

### ২.৭ ছবির text-এ ভুল থেকে গেলে

- Correction-এর পরেও ছবির text-এ ভুল থাকলে `OCR error` tick দিন। **Annotation করার সময় নিজে ভুলটা ঠিক করবেন না।**

### ২.৮ Quote করা, report করা ও অন্যের নামে বলা কথা (v0.4)

#### কার perspective থেকে label করবেন?

**যাঁর কথা quote করা হয়েছে, তাঁর perspective থেকে নয়; label করুন post-এর perspective থেকে।**

CampNet record করে, একটা post তার audience-কে influence করতে নিজে কোন persuasion technique ব্যবহার করছে। Quote করা speaker-এর কথায় technique থাকতেই পারে, কিন্তু শুধু quote করা হয়েছে বলেই সেটা post-এর technique হয়ে যায় না।

তাই আগে বুঝতে হবে, quote করা কথাটাকে post-টা:

- **support করছে বা নিজের কথা বানিয়ে নিচ্ছে;**
- **criticise বা reject করছে; নাকি**
- **শুধু অন্যের কথা হিসেবে জানাচ্ছে।**

**নিজেকে প্রশ্ন করুন:** post-টা কি quote করা কথাটাকে নিজের message-এর অংশ বানাচ্ছে, নাকি শুধু reader-কে জানাচ্ছে যে অন্য কেউ এটা বলেছেন?

#### Rules

**১. Neutral reporting: speaker-এর technique post-এর ওপর চাপাবেন না।**

Post যদি কারো কথা শুধু quote বা report করে, আর নিজে সেটাকে support, promote বা oppose না করে, তাহলে speaker-এর technique-এর জন্য post-কে label দেবেন না।

তবে post-এর নিজের caption, লেখা বা presentation-এ আলাদা কোনো technique থাকলে সেটা label করুন। Post-এর নিজের কোনো technique না থাকলে `NONE` দিন।

**২. Endorsement বা promotion: যে technique post নিজের করে নিয়েছে, সেটা label করুন।**

Post যখন quote করা কথাটাকে স্পষ্টভাবে support বা promote করে, অথবা নিজের message বানিয়ে নেয়, তখন quote-এর ভেতরের technique-টাই post-এর technique হিসেবে label করুন।

Endorsement-এর evidence হতে পারে:

- কথাটার সঙ্গে সরাসরি agree করা;
- speaker বা তাঁর কথার প্রশংসা করা;
- কথাটা share করতে বা সে অনুযায়ী কিছু করতে বলা;
- এমনভাবে লেখা, যাতে quote করা কথাটা সত্য বা justified মনে হয়।

Example: **"ক-দলের আসল চেহারা ফাঁস করলেন অমুক নেতা।"**

এখানে post শুধু জানাচ্ছে না যে নেতা কিছু বলেছেন। "আসল চেহারা ফাঁস" বলে কথাটাকে সত্য হিসেবেই তুলে ধরছে। তাই এটা endorsement।

মনে রাখবেন, **শুধু quote করা মানেই endorse করা নয়।** Post যে কথাটা support করছে, তার স্পষ্ট evidence থাকতে হবে।

**৩. Criticism বা rejection: quote-এর technique নয়, post-এর নিজের response label করুন।**

Post যদি quote করা কথাটাকে challenge, reject বা correct করে, অথবা তা নিয়ে ঠাট্টা করে, তাহলে speaker-এর technique post-এর ওপর চাপাবেন না।

বরং আলাদা করে দেখুন, post-এর নিজের লেখায় বা ছবিতে কোনো technique আছে কি না। থাকলে সেটা label করুন।

**৪. Mention করা আর use করা এক নয়।**

অন্যের loaded বা persuasive শব্দ post-এ আসতে পারে শুধু discuss, question, explain বা analyse করার জন্য। তখন ওই শব্দগুলো post-এর নিজের technique-এর evidence নয়।

Post নিজে কোনো technique ব্যবহার করলে শুধু সেটাই label করুন।

**৫. ছবির ভেতরের quote।**

ছবির ভেতরের লেখাও post-এর অংশ। তাই caption, কথাটা কার নামে দেওয়া (attribution) আর ছবির presentation, সব মিলিয়ে সেটা পড়ুন।

- সাধারণ একটা news card যদি speaker-এর নাম স্পষ্ট করে দেয় আর নিজে কোনো পক্ষ না নেয়, তাহলে সেটা neutral reporting।
- Post যদি ছবির কথাটাকে স্পষ্টভাবে নিজের message হিসেবে তুলে ধরে, তাহলে ওপরের **endorsement** rule মানুন।
- Caption নেই বলেই ধরে নেবেন না যে post কথাটা endorse করছে। ছবিটা dramatic, colourful বা চোখে পড়ার মতো হলেও সেটা endorsement-এর evidence নয়। Post কথাটা নিজের করে নিচ্ছে বা promote করছে, এমন স্পষ্ট evidence খুঁজুন।
- Quote-টা neutral হলেও ছবি নিজে আলাদা কোনো visual technique ব্যবহার করতে পারে। Definition মিললে সেটা আলাদাভাবে label করুন। যেমন, ছবির visual treatment যদি কোনো target-এর ওপর ভালো বা খারাপ গুণ চাপায় বা strong emotion জাগাতে ব্যবহার হয়, তাহলে `TE` বিবেচনা করুন।

**৬. Post-এর position clear নয়।**

Post-এ একটা কথা আছে বলেই ধরে নেবেন না যে post সেটা endorse করছে।

Post কথাটা নিজের করে নিচ্ছে, নাকি শুধু report করছে, তা নিয়ে confident না হলে নিজের best judgement দিয়ে label করুন। সঙ্গে `Unsure` tick দিন আর ছোট একটা note লিখুন (Section ২.৪)।

#### Evidence কীভাবে mark করবেন

- Post যদি quote-এর technique-টা নিজের করে নেয়, তাহলে quote-এর সেই শব্দগুলো **text span** হিসেবে mark করুন।
- Quote-টা ছবির ভেতরে থাকলে corrected image text-এ ওই শব্দগুলো select করুন। শব্দের চারপাশে box আঁকবেন না।
- আলাদা **image box** আঁকবেন শুধু তখন, যখন ছবিতে দেখা যাওয়া কোনো কিছু নিজেই একটা visual technique-এর evidence।
- Caption আর ছবির ভেতরের লেখা, দুটোই text। দুটো একসঙ্গে আছে বলেই label `cross-modal` হয় না। `cross-modal` দিন শুধু তখন, যখন technique-টার জন্য **text span** আর **image box** দুটোই লাগে (Section ২.১)।

#### Example (সবগুলো বানানো)

ধরুন, একটা ছবিতে এই কথাটা লেখা আছে:

> "ক-দল দেশ বিক্রি করে দিয়েছে" - অমুক নেতা

| Caption বা presentation | কীভাবে label করবেন |
|---|---|
| **"একদম সত্যি কথা! শেয়ার করুন।"** | Post কথাটা endorse করছে। Quote-এর সংশ্লিষ্ট শব্দগুলোয় `SM` দিন। |
| **"ক-দলের আসল চেহারা ফাঁস করলেন অমুক নেতা।"** | লেখার ধরনেই কথাটাকে সত্য হিসেবে দেখানো হচ্ছে, অর্থাৎ post এটা endorse করছে। Quote-এর সংশ্লিষ্ট শব্দগুলোয় `SM` দিন। |
| **"অমুক বিশেষজ্ঞ বলেছেন, তাই এটাই সত্য।"** (ছবির কথাটা ওই expert-এর নামেই quote করা।) | Post কথাটা endorse করছে। Quote-এর সংশ্লিষ্ট শব্দগুলোয় `SM` দিন। আবার, কথাটা সত্য হওয়ার প্রমাণ হিসেবে দেখানো হচ্ছে speaker-এর status-কে। তাই caption-এ `OTHER: Appeal to authority` দিন। |
| **"গতকালের সমাবেশে অমুক নেতার বক্তব্য।"** | Neutral reporting। অন্য কোনো technique না থাকলে `NONE`। |
| **"এই অভিযোগের কোনো ভিত্তি নেই।"** | Quote-এর `SM` label করবেন না। Post-এর নিজের লেখা ও presentation-এ অন্য কোনো technique আছে কি না, আলাদাভাবে দেখুন। |
| **"এই দালালের কথা কেউ বিশ্বাস করবেন না।"** | Quote-এর `SM` label করবেন না। কিন্তু post-এর নিজের শব্দ **"দালালের"** একটা label। এই শব্দে `NC` দিন। |
| **Caption নেই; সাধারণ news card-এ কথাটা স্পষ্টভাবে অমুক নেতার নামে দেওয়া।** | Neutral reporting। অন্য কোনো technique না থাকলে `NONE`। |
| **Caption নেই; কথাটা কারো নামে নয়, post-এর নিজের claim হিসেবে দেওয়া।** | এটাকে post-এর নিজের message ধরুন। Claim-এ যে technique আছে, definition মিললে সেটা label করুন। |
| **Quote-টা neutral ভাবে report করা, কিন্তু ছবিটা আলাদাভাবে স্পষ্ট emotional বা symbolic treatment ব্যবহার করছে।** | Quote-এর technique post-এর ওপর চাপাবেন না। ছবি নিজে `TE`-এর definition পূরণ করলে তবেই `TE` দিন। |

**মনে রাখবেন:** quote-এর ভেতরে একটা technique আছে মানেই post সেটা ব্যবহার করছে, তা নয়। Post নিজে কী বলছে আর কীভাবে persuade করছে, সেটাই label করুন।

Quote করা claim-টা সত্য না মিথ্যা, তা এই rule দিয়ে ঠিক করা হয় না।

### ২.৯ Irony ও sarcasm (v0.2)

- **Irony বা sarcasm নিজে কোনো propaganda technique নয়।** এগুলো কথা বলার একেকটা ধরন। Irony বা sarcasm-টা কোন technique-এর কাজ করছে, সেটা খুঁজে বের করে সেই label দিন (Piskorski et al., 2023 অনুসারে)।
- **Irony (বিদ্রূপ):** মুখে যা বলা হচ্ছে, আসলে বোঝানো হচ্ছে তার উল্টো বা অন্য কিছু। কোনো contradiction দেখাতে, কোনো situation-এর সমালোচনা করতে বা সরাসরি না বলে নিজের judgement বোঝাতে irony ব্যবহার হতে পারে।
- **Sarcasm (ব্যঙ্গ):** এটাও এক ধরনের irony, তবে এর উদ্দেশ্য কাউকে বা কিছুকে নিয়ে ঠাট্টা করা, অথবা অবজ্ঞা বা সমালোচনা প্রকাশ করা। কথাটা প্রায়ই শুনতে positive লাগে, কিন্তু বোঝানো হয় negative কিছু।
- **প্রশংসার আড়ালে ঠাট্টা** ("বাহ, কী মহান নিয়ম!") → `LL`, charge negative।
- **Mocking label** ("চেতনাবাজ") → `NC`।
- **কোনো claim নিয়ে ঠাট্টার সুরে সন্দেহ** → `DO`।
- **পরিচিত phrase ironic ভাবে বলা** (একের পর এক ব্যর্থতার কথা বলে শেষে "... সোনার বাংলাদেশ!") → `LL`।

#### Annotation-এর মূলনীতি

Post-এ irony বা sarcasm আছে, শুধু সেজন্য label দেবেন না। এর পেছনে যে propaganda technique কাজ করছে, সেটাই label করুন। Irony আর sarcasm বুঝতে হয় context দেখে। এগুলো ধরতে পারলে কথাটার আসল meaning আর ঠিক label, দুটোই বোঝা সহজ হয়।

### ২.১০ Threat, violence-এর ডাক ও গালাগাল (v0.4)

- Threat, violence-এর ডাক, sexual harassment বা শুধু গালি **নিজে কোনো persuasion technique নয়**।
- এসবের *পাশাপাশি* post-এ যে technique আছে, সেটা label করুন: গালির ভেতরে label থাকলে → `NC`; "ওর ফাঁসি চাই"-এর মতো আলাদা দাঁড়ানো chant → `OTHER: Slogans` (Section ৪.৯)।
- কোনো technique না থাকলে `NONE` দিন। Threat বা গালির জন্য `OTHER` **দেবেন না**।
- এ রকম post-এ `abuse/threat` tick দিন, যাতে পরে filter করা যায়। এটা একটা flag, technique নয়। তাই post-এ কোনো technique না থাকলে `NONE`-ও tick দিন।
- **অন্যের threat বা গালির খবর:** post যদি অন্য কারো threat বা গালি শুধু neutral ভাবে report করে, তাহলে `abuse/threat` tick দেবেন না (Section ২.৮-এর সঙ্গে মিলিয়ে দেখুন)। Post যদি সেই threat বা গালিকে support করে, অথবা নিজে থেকে threat বা গালি যোগ করে, তাহলে tick দিন।
- **মৃত্যু চাওয়া chant:** "ওর ফাঁসি চাই"-এর মতো chant হলে `abuse/threat` tick দিন, সঙ্গে `OTHER: Slogans` label-ও দিন। Post যদি chant-টা শুধু neutral ভাবে report করে, তাহলে tick দেবেন না।

#### কোন শব্দের meaning কী

| Term | Definition | Example (বানানো) |
|---|---|---|
| Threat | Writer বা তার পক্ষের কেউ কোনো person বা group-এর ক্ষতি করবে, এমন কথা সরাসরি বা ইঙ্গিতে বলা। | "রাস্তায় বের হলে তোর হাত-পা ভেঙে দেব।" |
| Violence-এর ডাক | কোনো person বা group-এর ক্ষতি করতে অন্যদের বলা, অথবা তাদের মৃত্যু চাওয়া। | "ওদের যেখানে পাবেন, সেখানেই পেটান।" |
| Sexual harassment | কোনো person বা group-কে লক্ষ্য করে যৌন গালি, অবাঞ্ছিত যৌন মন্তব্য বা যৌন threat। | কোনো নারীর ছবির নিচে তার শরীর নিয়ে যৌন মন্তব্য। |
| শুধু গালি | কোনো person বা group-কে লক্ষ্য করে গালি বা অপমানের শব্দ। গালিটা একই সঙ্গে label হলে `NC`-ও দিন। | "তুই একটা গাধা।" → tick দিন, আর "গাধা"-তে `NC` |

শুধু এগুলোর জন্য tick দেবেন না:

- সমালোচনা, কড়া হলেও: "এই সিদ্ধান্ত ভুল, মন্ত্রী ব্যর্থ।"
- এমন সাবধানবাণী, যেখানে কেউ ক্ষতি করার threat দিচ্ছে না: "এই চুক্তি হলে দেশ শেষ।" এখানে `FP` হয় কি না দেখুন।
- আইনি ব্যবস্থার দাবি: "দোষীদের বিচার চাই।"

#### Persuasion technique-এর সঙ্গে পার্থক্য কী

Post **কীভাবে** reader-এর চিন্তা বা কাজ বদলাতে চাইছে, সেটাই persuasion technique। আর threat, গালি বা harassment হলো কাউকে লক্ষ্য করে বলা **ক্ষতিকর কথা**। একটা post-এ যেকোনো একটা থাকতে পারে, দুটোই থাকতে পারে, আবার কোনোটাই না-ও থাকতে পারে। তাই দুটো আলাদা করে check করুন।

| Example (বানানো) | Technique | `abuse/threat` |
|---|---|---|
| "ওরা এলে দেশ শেষ, ওদের ভোট দেবেন না।" | `FP` | না |
| "কাল তোর বাড়ি এসে তোকে মারব।" | `NONE` | tick দিন |
| "এই দালালদের যেখানে পাবেন, পেটান।" | "দালালদের"-এ `NC` | tick দিন |
| "আজ বিকেল ৫টায় মাঠে খেলা আছে।" | `NONE` | না |

`FP` আর threat সহজেই গুলিয়ে যায়। `FP` কোনো danger দেখিয়ে **reader**-কে সাবধান করে, যাতে তার support পাওয়া যায়। আর threat-এ writer বা তার পক্ষের কেউ **target**-এর ক্ষতি করার কথা বলে।

### ২.১১ Fixed phrase evidence নয় (v0.4)

- কিছু শব্দ আসে **fixed phrase**-এর অংশ হয়ে; writer সেগুলো effect তৈরির জন্য বেছে নেননি। এমন শব্দ evidence হিসেবে mark করবেন না:
  - ধর্মীয় সম্মানসূচক শব্দ ও দোয়ার পরিচিত বাক্য: মহান আল্লাহ, মহানবী, "আল্লাহ হেদায়েত দান করুন";
  - official title ও খেতাব: বীরশ্রেষ্ঠ, বীর মুক্তিযোদ্ধা, বঙ্গবীর;
  - event ও দিবসের প্রচলিত নাম: মহান মুক্তিযুদ্ধ, মহান বিজয় দিবস, পিলখানা ট্রাজেডি;
  - film, বই, গান, page বা party-র নাম ("তাণ্ডব" নামের film);
  - literal ব্যবহার: পুরোনো building বা জায়গার জন্য "ঐতিহাসিক"।
- কিন্তু একই phrase ironic ভাবে বললে (Section ২.৯) বা ঘুরিয়ে কারো label বানালে সেটা **evidence**।
- Real comment-এ "মহান"-এর প্রায় ৫৯% ব্যবহারই ছিল ধর্মীয় সম্মান বোঝাতে।

### ২.১২ AI tool ও web search-এর ব্যবহার (v0.3)

- **শেখার জন্য AI tool ব্যবহার করতে পারেন।** যেমন কোনো propaganda technique বুঝতে, definition ঝালিয়ে নিতে, annotation guideline পড়তে বা অচেনা concept clear করতে। তবে শুধু general প্রশ্ন করবেন বা বানানো example দেবেন।
- **যে post annotate করছেন, সেটার জন্য ব্যবহার করবেন না।** আসল post বা ছবি পড়তে, translate করতে, meaning বুঝতে বা label দিতে কখনো ChatGPT, Gemini, অন্য কোনো AI tool, translation app বা web search ব্যবহার করবেন না।
- **Data কখনো share করবেন না।** Dataset-এর কোনো post, ছবি, caption বা annotation-এর অন্য কিছু কোনো AI tool, translation service বা বাইরের অন্য কোনো service-এ upload, paste বা share করবেন না। Post-টা নিজে type করে দিলে বা describe করলেও সেটা share করাই হলো।
- **AI-এর উত্তর শুধু একটা reference।** কোনো technique বা বানানো example নিয়ে AI যা বলে, তা ভুল হতে পারে। AI কোনো label suggest করলে সেটাকে কখনো correct বা final ধরে নেবেন না। Codebook-এর সঙ্গে না মিললে codebook-ই মানবেন।
- **প্রতিটি final label আপনার নিজের হতে হবে।** Post-টা নিজে দেখুন, নিজে বুঝুন, তারপর এই codebook মেনে নিজের judgement-এ label দিন।

#### এটা কেন important

মানুষ একটা post কীভাবে বোঝে আর judge করে, annotation-এর উদ্দেশ্য সেটাই ধরে রাখা। AI-এর suggestion ভুল বা misleading হতে পারে, এই project-এর definition-এর সঙ্গে না-ও মিলতে পারে। তাই post-এ কোনো technique আছে কি না, আর থাকলে কোন label দেবেন, সেটা আপনাকেই decide করতে হবে।

### ২.১৩ Visual evidence: ছবি কীভাবে পড়বেন ও mark করবেন

Post-এ এক বা একাধিক ছবি থাকলে এই section-টা কাজে লাগবে। এখানে বলা হয়েছে visual evidence কীভাবে বুঝবেন; labeling interface কীভাবে চালাবেন, তা নয়।

**আগে পুরো ছবিটা দেখুন।** ছোট কোনো detail-এ যাওয়ার আগে পুরো ছবিতে চোখ বুলিয়ে নিন। খেয়াল করুন মানুষ, group, জিনিসপত্র, symbol, জায়গা, background, colour, কোনটা কোথায় সাজানো, কীভাবে crop করা, ওপরে কিছু বসানো (overlay) বা edit করা হয়েছে কি না। তারপর post-এর text আর corrected image text-এর সঙ্গে মিলিয়ে ছবিটা বুঝুন। কোনো context না থাকলে outside information দিয়ে সেই ফাঁক পূরণ করবেন না।

**ছবিতে কী আছে শুধু তা নয়, ছবিটা কী কাজ করছে সেটা দেখুন।** পতাকা, religious symbol, অস্ত্র, uniform, হাতকড়া, কাঁদতে থাকা মানুষ, ভিড়, আগুন, রক্ত, dramatic colour বা close-up থাকলেই ছবিটা propaganda হয়ে যায় না। নিজেকে জিজ্ঞেস করুন, এই post-এ ছবিটা কী করছে: কোনো target-এর সঙ্গে ভালো বা খারাপ গুণ জুড়ে দিচ্ছে? কোনো threat দেখাচ্ছে? Group identity-কে কাজে লাগাচ্ছে? কাউকে accuse করছে? নাকি strong emotion জাগাচ্ছে? কোনো কিছু যদি ছবিতে শুধু থাকে, কিন্তু persuade করায় তার স্পষ্ট কোনো role না থাকে, তাহলে শুধু সেটার জন্য label দেবেন না।

**Visual evidence-টুকু mark করুন।** ছবির সবচেয়ে ছোট যে অংশ label-টাকে স্পষ্টভাবে support করে, তার চারপাশে box আঁকুন। Meaning যদি দুই বা তার বেশি জিনিসের সম্পর্কের ওপর নির্ভর করে (যেমন, একজন মানুষকে কোনো symbol-এর পাশে দেখানো), তাহলে সম্পর্কটা বুঝতে যা যা লাগে, সব box-এ রাখুন। Unrelated background ঢুকিয়ে box বড় করবেন না। তবে evidence যদি পুরো ছবির composition হয় আর ছোট অংশে তা বোঝানো না যায়, তাহলে বড় box দেওয়া যেতে পারে।

**ছবির ভেতরের লেখাও text।** Technique-টা যদি ছবিতে লেখা শব্দের মধ্যে থাকে, তাহলে corrected image text-এ span select করুন; তার বদলে image box দেবেন না। লেখা বাদে ছবির visual সাজানোটাও একই technique-এর evidence হলে সেটা আলাদাভাবে mark করুন। Caption আর ছবির ভেতরের লেখা, দুটোই text; শুধু এই দুটো মিলে `cross-modal` হয় না। `cross-modal` দিন শুধু তখন, যখন technique-টা বুঝতে অন্তত একটা text span আর লেখা নয় এমন অন্তত একটা visual element, দুটোই লাগে।

**কোন label-এর জন্য ছবিতে কী দেখবেন, নিচের table-এ আছে।** এগুলো visual cue, automatic rule নয়। Label দেওয়ার আগে পুরো definition আর tie-breaker মিলিয়ে নিন।

| Label | ছবিতে কী খুঁজবেন | শুধু যেটুকু থাকলে যথেষ্ট নয় |
|---|---|---|
| `TE`: `transfer` | কোনো person, group বা idea-র সঙ্গে একটা symbol বা scene এমনভাবে জুড়ে দেওয়া, যাতে তার ভালো বা খারাপ গুণ ওই target-এর ওপর গিয়ে পড়ে। Target আর symbol/scene, সম্পর্কটা দেখাতে যা লাগে তা mark করুন। | পতাকা, religious symbol, colour filter বা historical monument ছবিতে আছে, কিন্তু কোনো target-এর সঙ্গে স্পষ্ট association বা persuade করার উদ্দেশ্য নেই। |
| `TE`: `strong emotion` | একটা scene বা visual treatment দিয়ে strong feeling (যেমন শোক, ঘৃণা, গর্ব বা ক্ষোভ) জাগিয়ে audience-কে influence করা। ছবির যে অংশ থেকে emotion-টা আসছে, সেটা mark করুন। | ছবিতে দুঃখ, আঘাত বা dramatic ঘটনা দেখা যাচ্ছে, কিন্তু post সেটা neutral, documentary ভাবে ব্যবহার করছে। |
| SM | ছবি নিজেই কোনো person বা group-এর honesty, moral character বা reputation নিয়ে negative claim করছে বা ইঙ্গিত দিচ্ছে (যেমন, কাউকে criminal হিসেবে দেখানো স্পষ্ট accusatory montage)। যে visual element থেকে accusation বা ইঙ্গিতটা আসছে, সেটা mark করুন। | Arrest, court, investigation, টাকা বা হাতকড়ার neutral ছবি। এসব জিনিস ছবিতে থাকলেই accusation হয় না। |
| FP | ছবিতে কোনো person, group বা alternative-কে danger হিসেবে দেখানো হচ্ছে; অথবা কোনো idea বা কাজ accept বা reject করানোর জন্য fear বা prejudice-এর argument-কে ছবিটা support করছে। দেখা গেলে threat-টা আর সেটা যে group বা target-এর সঙ্গে জোড়া, দুটোই mark করুন। | আগুন, অস্ত্র, রক্ত বা ভয়ের scene আছে, কিন্তু স্পষ্ট কোনো ভয়ের message নেই, কোনো দিকে push-ও করা হচ্ছে না। |
| FW | কোনো group symbol, shared history বা identity দিয়ে audience-এর group pride, loyalty বা স্বার্থে আবেদন করা হচ্ছে, যাতে তারা ছবির কোনো message, demand বা কাজকে support করে। Symbol-টা আর যে visual অংশ সেটাকে ওই আবেদনের সঙ্গে জুড়ছে, তা mark করুন। | National পতাকা, মানচিত্র, monument বা religious symbol শুধু decoration হিসেবে বা neutral greeting-এ ব্যবহার করা। |
| `LL`, `NC`, `DO`, `EM` | আমাদের এখনকার label list-এ এগুলো text-based। Evidence যদি ছবির ভেতরের শব্দে থাকে, তাহলে corrected image text-এ শব্দগুলো mark করুন। | শুধু visual mood, colour বা কোনো জিনিস আছে, কিন্তু দরকারি শব্দ নেই। শুধু ছবি দেখে এই text-based label-গুলো দেবেন না। |
| OTHER | Visual evidence দিন শুধু তখন, যখন বেছে নেওয়া SemEval technique-টা সত্যিই ছবির মাধ্যমে কাজ করছে। ওই technique-এর definition মেনে চলুন। | ছবিটা persuasive বা dramatic লাগছে, শুধু এই কারণে `OTHER` দেওয়া। |

**শুধু ছবি আছে, এমন post।** ছবির সব technique-এ caption লাগে না। ছবি নিজেই স্পষ্টভাবে কোনো technique-এর definition পূরণ করলে label দিন। তবে শুধু ছবির বিষয় দেখে hidden message কল্পনা করবেন না। Technique-টা যদি post-এর text-এর সঙ্গে মিলিয়ে পড়লেই কেবল বোঝা যায়, তাহলে দুই ধরনের evidence-ই mark করুন আর ওই label-এ `cross-modal` দিন।

**কয়েকটা ছবি আছে, এমন post।** প্রতিটি ছবি দেখুন। Evidence যে ছবিতে, mark-ও সেই ছবিতেই করুন; একটা ছবি দেখে বাকিগুলো একই রকম ধরে নেবেন না। পুরো post-এর সব evidence-এর label মিলিয়েই post-এর label (union, Section ১)।

**ছবির meaning clear না হলে।** কোনো symbol, person বা scene কী বোঝাচ্ছে, তা guess করবেন না। Evidence যে interpretation-কে সবচেয়ে বেশি support করে, সেটা নিন, `Unsure` tick দিন আর কেন sure নন তা অল্প কথায় লিখুন। চোখে দেখা যায় এমন evidence যদি কোনো technique-কে support না করে, তাহলে ছবিটা political, religious, emotional বা controversial বলেই label দেবেন না।
