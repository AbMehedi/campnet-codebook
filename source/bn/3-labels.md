## ৩. Label (প্রতিটি technique-এর জন্য একটা block)

প্রতিটি block-এ একই field, একই order-এ আছে। **Evidence type** বলে দেয় এই technique-এর evidence সাধারণত কোথায় থাকে। **যেসব label-এর সঙ্গে প্রায়ই আসে** থেকে জানবেন, label-গুলো আলাদা করতে কোন tie-breaker দেখতে হবে।

### LL (Loaded Language)

- **ID:** LL
- **SemEval parent:** Pathos
- **Evidence type:** text
- **Definition:** কোনো event, কাজ, decision, situation বা জিনিস নিয়ে reader-এর মনে strong feeling তৈরি করতে emotional শব্দ ব্যবহার করা। Feeling-টা positive হতে পারে, negative-ও হতে পারে। একই information neutral শব্দেও দেওয়া যেত, কিন্তু writer ইচ্ছা করে emotional শব্দ বেছে নিয়েছেন, যাতে reader প্রভাবিত হয়। শব্দটা কোনো নির্দিষ্ট person বা group-এর গায়ে লাগানো label হলে সেটা `LL` নয়, `NC`।
- **কীভাবে চিনবেন:**
  1. **আগে candidate শব্দ খুঁজুন।** নিচের শব্দগুলো শুধু clue। এগুলো পেলেই `LL` দেবেন না, প্রতিবার ২ থেকে ৪ নম্বর step মিলিয়ে নিন।
     - Strong adjective বা noun: জঘন্য, নির্লজ্জ, বর্বর, ঐতিহাসিক, মহান, অপূর্ব।
     - Emotional verb, metaphor ও idiom: "দেশটাকে গিলে খাচ্ছে", "রক্ত ঝরছে", "গায়ে কাঁটা দেওয়া"।
     - আবেগ প্রকাশের শব্দ (interjection): ছিঃ, হায়রে, আফসোস, ধিক্কার; প্রশংসার ক্ষেত্রে সাব্বাশ, স্যালুট।
     - একটানা punctuation: "!!!", পরপর দাঁড়ি "।।।"।
  2. **Head test:** শব্দটা কাকে বা কী describe করছে? Event, কাজ, decision, situation বা জিনিস হলে → `LL`। Person বা group, অথবা তাদের বদলে বসা কোনো noun হলে → `NC` (Section ৪.১)।
  3. **Substitution test:** শব্দটার জায়গায় একটা neutral শব্দ বসিয়ে দেখুন। Information একই থাকল, শুধু emotion কমল → `LL`। Information-ই বদলে গেল → শব্দটা descriptive, `LL` নয়।
  4. **Influence test:** reader-কে কি কোনো কিছু judge করতে push করা হচ্ছে? Writer শুধু নিজের feeling, joke, surprise বা thanks জানালে → `LL` নয়।
- **Charge (আবেগের দিক):** একটা `LL` span positive, negative বা ironic হতে পারে। প্রথম pilot-এ এটা record করা হয় না; পরের pilot-এ যোগ হতে পারে।
- **কখন এই label দেবেন:**
  1. positive emotional শব্দ ("ঐতিহাসিক বিজয়");
  2. প্রশংসার আড়ালে ঠাট্টা, আর ironic ভাবে বলা পরিচিত phrase (Section ২.৯; charge = negative);
  3. কারো ক্ষতি হওয়াকে বাহবা দেওয়া ("দারুণ মার হয়েছে");
  4. কোনো situation নিয়ে একটার পর একটা emotional phrase;
  5. বাংলা post-এর ভেতরে Banglish বা English emotional শব্দ ("joghonno", "nirlojjo", "chi chi");
  6. নিজের feeling বলে আসলে target সম্পর্কে একটা verdict দেওয়া (কোনো ভাষণের প্রশংসায় "শুনলেই গায়ে কাঁটা দেয়")।
- **কখন এই label দেবেন না:**
  1. Person বা group-এর গায়ে লাগানো label বা nickname, positive হোক বা negative → `NC`।
  2. Size, amount বা importance নিয়ে claim ("ইতিহাসের সবচেয়ে বড়") → `EM`। শব্দটা emotion-ও বহন করলে দুটোই দিন (Section ৪.৩)। Harm-কে নরম শব্দে হালকা করে দেখানো (euphemism) → `EM` (minimisation)।
  3. কারো character বা honesty নিয়ে accusation → `SM`।
  4. Slogan ("… জিন্দাবাদ") → `OTHER: Slogans`।
  5. Fixed phrase, title, নাম বা literal meaning-এ ব্যবহার → কোনো label নয় (Section ২.১১)।
  6. Personal feeling, joke, surprise বা thanks, যেখানে কাউকে influence করার চেষ্টা নেই ("আজ খুব মন খারাপ", "অসাধারণ ভিডিও ভাই") → `NONE`।
  7. অন্যের emotional কথা neutral ভাবে quote করা বা শুধু mention করা → `NONE` (Section ২.৮)।
- **যেসব label-এর সঙ্গে প্রায়ই আসে:** NC, EM, SM → Section ৪.১ (SM/NC/LL), Section ৪.৩ (EM/LL)।
- **Example (বানানো):**
  1. ✔ positive: "কী ভয়ংকর লজ্জার সিদ্ধান্ত! এমন **জঘন্য** কাজ মানুষ মেনে নেবে না।" → span: "জঘন্য" (এবং "ভয়ংকর লজ্জার")। *(বানানো)*
  2. ✔ positive (ironic): "দুই বছরে তিনবার ভাড়া বাড়ল, **বাহ, কী উন্নয়ন!**" → span: "বাহ, কী উন্নয়ন!"; charge negative। *(বানানো)*
  3. ✘ negative: "সরকার আজ নতুন বাজেট ঘোষণা করেছে।" → `NONE` (কোনো emotional শব্দ নেই)। *(বানানো)*
  4. ✘ negative (trap): "সংস্কারের অভাবে **ঐতিহাসিক** জমিদারবাড়িটি ভেঙে পড়ছে।" → `LL` নয়: এখানে "ঐতিহাসিক" মানে পুরোনো (Section ২.১১)। *(বানানো)*

### NC (Name Calling / Labelling)

- **ID:** NC
- **SemEval parent:** Ethos
- **Evidence type:** text (image possible)
- **Definition:** কোনো person বা group-এর গায়ে একটা ছোট label, title বা nickname লাগিয়ে দেওয়া, যাতে reader কোনো reason ছাড়াই তাকে hate বা fear করে, অথবা love বা praise করে। এখানে argument থাকে না, label-টাই reader-এর হয়ে judgement দিয়ে দেয়। Label সাধারণত একটা noun বা adjective phrase হয়, পুরো argument বা accusation নয়। Positive label-ও ("জাতির ত্রাণকর্তা") `NC`। গালি বা অপমানের শব্দ label হিসেবে ব্যবহার হলে সেটাও `NC`।
- **কীভাবে চিনবেন:**
  - Target + label: "ওই দালালগুলো", "দেশদ্রোহীর দল", "স্বৈরাচার অমুক"।
  - Target সম্পর্কে বলা label: "ক-দল এখন নোংরা হয়ে গেছে", "আমরা জাতি হিসেবে নির্লজ্জ"। এখানে শব্দটা একটা group-কে describe করছে, তাই `LL` নয়, `NC`।
  - প্রশংসার label, আর label হিসেবে ব্যবহার করা প্রশংসার metaphor: "জাতির গর্ব", "আশার আলো", "সত্যিকারের দেশপ্রেমিক"।
  - Mocking label ও ব্যঙ্গ করে বানানো শব্দ: "চেতনাবাজ", "'বীর' অফিসার"।
  - "তথাকথিত" + person বা group: "তথাকথিত বুদ্ধিজীবী"। Real comment-এ "তথাকথিত"-এর ৭টি ব্যবহারের ৬টিই ছিল এ রকম label।
  - বিকৃত করা নাম বা mocking nickname; quotation mark-এর ভেতরে label: 'উন্নয়নের কারিগর'।
  - কারো ছবির ওপর label লেখা থাকলে ছবির corrected text-এ span দিন।
- **কখন এই label দেবেন:** positive label; Banglish label ("razakar", "dalal"); group-এর label (party, profession, religion, ethnicity, nation); label হিসেবে ব্যবহার করা গালি বা অপমানের শব্দ; পরপর কয়েকটা label থাকলে সব মিলিয়ে একটা span (Section ২.২)। Quotation mark থাকলে সেটাও span-এর ভেতরে রাখুন।
- **কখন এই label দেবেন না:**
  - অপরাধ বা খারাপ character নিয়ে পুরো accusation → `SM` (সঙ্গে label-ও থাকলে `NC` + `SM`)। Noun "দালাল" → `NC`; কিন্তু verb phrase "দালালী করেন" একটা accusation → `SM`।
  - Emotional শব্দ আছে, কিন্তু কোনো target-এর গায়ে লাগানো নয় → `LL`।
  - Neutral পরিচয় ("দলের সাধারণ সম্পাদক", "মন্ত্রী") → `NONE`।
  - Official title বা সম্মানসূচক উপাধি (বীরশ্রেষ্ঠ, বীর মুক্তিযোদ্ধা) → কোনো label নয় (Section ২.১১)।
  - ইতিহাসের কোনো ঘৃণিত group-এর সঙ্গে সরাসরি comparison ("এরা হানাদারদের মতোই আচরণ করছে") → `OTHER: Reductio ad hitlerum`। "রাজাকার" শব্দের rule:
    - আজকের কোনো person বা group-এর label হলে ("নব্য রাজাকার", "রাজাকারের দল") → `NC`;
    - সরাসরি comparison হলে ("রাজাকারদের মতোই আচরণ") → `OTHER: Reductio ad hitlerum`;
    - ১৯৭১-এর সহযোগীদের historical description হলে → `NONE`।
  - Threat বা গালি আছে, কিন্তু কোনো label নেই → `NC` নয় (Section ২.১০)।
  - News report-এ label-টা neutral ভাবে quote করা বা শুধু mention করা → `NONE` (Section ২.৮)।
- **যেসব label-এর সঙ্গে প্রায়ই আসে:** SM, LL, DO, EM → Section ৪.১ (SM/NC/LL), Section ৪.৭ (NC/FW)।
- **Example (বানানো):**
  - ✔ positive: "ওই **দালালগুলো** আবার মাঠে নেমেছে।" → span: "দালালগুলো"। *(বানানো)*
  - ✔ positive (প্রশংসা): "**জাতির আশার আলো** অমুক নেতা আজ এলাকায় আসছেন।" → span: "জাতির আশার আলো"। *(বানানো)*
  - ✘ negative: "সমাবেশে এক বক্তা প্রতিপক্ষকে 'দালাল' বলেছেন বলে জানিয়েছেন আমাদের প্রতিবেদক।" → `NONE` (neutral news, Section ২.৮)। *(বানানো)*

### SM (Smears)

- **ID:** SM
- **SemEval parent:** Ethos
- **Evidence type:** text / image
- **Definition:** কোনো person বা group-এর moral character, honesty বা reputation-এ আঘাত করা, যাতে reader তাদের আর trust বা respect না করে। এটা strong negative claim হতে পারে, আবার শুধু ইঙ্গিতও হতে পারে; যেমন corruption, betrayal বা crime-এর accusation। Claim-টা সত্য কি না, সেটা দেখা আপনার কাজ নয়। `SM` সাধারণত একটা পুরো sentence বা clause হয়। ছবি দিয়েও হতে পারে, যেমন edit করে কাউকে criminal-এর মতো দেখানো।
- **কীভাবে চিনবেন:**
  - সরাসরি accusation: "জনগণের টাকা মেরে খেয়েছে", "দেশ বিক্রি করে দিয়েছে"।
  - Conspiracy-র accusation: "এটা অমুক দেশের ষড়যন্ত্র", "তাকে ফাঁসানোর ষড়যন্ত্র চলছে"। Real comment-এ "ষড়যন্ত্র"-এর ১০টি sample-এর ৯টিই ছিল এ রকম accusation, ভয় দেখানো নয়।
  - Label ছাড়াই moral character-এ আঘাত: "লাজলজ্জার বালাই নেই", "আবার ভণ্ডামি শুরু হয়েছে"।
  - পুরো group-কে dishonest বলা: "ওরা সবাই চোর"।
  - Scandal বা secret deal-এর ইঙ্গিত, গুজবের tone-এ বলা হলেও ("পর্দার আড়ালে টাকার লেনদেন হয়েছে")।
  - ছবি: edit করে কাউকে হাতকড়া, জেলখানা বা টাকার বস্তার সঙ্গে দেখানো (box আঁকুন)।
- **কখন এই label দেবেন:** fact-এর মতো করে বলা accusation; গুজবের tone-এ বলা accusation ("শোনা যাচ্ছে তিনি টাকা নিয়েছেন"; Section ৪.৪ দেখুন); conspiracy-র accusation; target একজন person হোক বা পুরো group; Banglish-এ লেখা হলেও।
- **কখন এই label দেবেন না:**
  - Moral accusation নেই, শুধু credibility বা competence নিয়ে প্রশ্ন → `DO`।
  - শুধু একটা ছোট label, কোনো accusation নেই → `NC`।
  - শুধু "তোমরাও তো একই কাজ করেছিলে" ধরনের পাল্টা accusation → `OTHER: Whataboutism`।
  - একটা complex problem-এর জন্য একজন person বা একটা group-কে একমাত্র কারণ বানানো ("ওর জন্যই সব হয়েছে") → `OTHER: Causal Oversimplification` (moral fault-ও বলা থাকলে + `SM`)।
  - Conspiracy-কে reader-এর জন্য danger হিসেবে দেখিয়ে কিছু করতে বলা ("সাবধান, দেশ দখলের ষড়যন্ত্র চলছে, রুখে দাঁড়ান") → `FP` (কাউকে accuse করলে + `SM`)।
  - Court case বা investigation-এর neutral news → `NONE`।
- **যেসব label-এর সঙ্গে প্রায়ই আসে:** NC, DO, LL, EM → Section ৪.১ (SM/NC/LL), Section ৪.৪ (DO/SM)।
- **Example (বানানো):**
  - ✔ positive: "ক-দলের নেতারা **জনগণের টাকা মেরে বিদেশে বাড়ি করেছে**।" → span: "জনগণের টাকা মেরে বিদেশে বাড়ি করেছে"। *(বানানো)*
  - ✘ negative: "অমুক কর্মকর্তার বিরুদ্ধে দুর্নীতির মামলা হয়েছে বলে আদালত সূত্রে জানা গেছে।" → `NONE` (neutral news)। *(বানানো)*

### FP (Appeal to Fear / Prejudice)

- **ID:** FP
- **SemEval parent:** Pathos, Logos
- **Evidence type:** text / image
- **Definition:** Reader-এর মনে fear, panic বা কোনো group সম্পর্কে prejudice জাগিয়ে তাকে কোনো idea, party বা decision-এর পক্ষে বা বিপক্ষে নেওয়া। শুধু ভয়ের শব্দ থাকাই যথেষ্ট নয়। ভয় দেখিয়ে post-টা reader-কে কী মানতে বা করতে বলছে, সেটা পরিষ্কার বোঝা যেতে হবে। কথাটা সরাসরি না বললেও চলে: "ওরা এলে সর্বনাশ" `FP`, কারণ এর স্পষ্ট message হলো "ওদের support করবেন না"। Threat-টা text-এ, ছবিতে, বা দুটো মিলিয়ে থাকতে পারে।
- **কীভাবে চিনবেন:**
  - Future নিয়ে "এটা হলে ওটা হবে" ধরনের threat: "… ক্ষমতায় আসলে দেশ জাহান্নাম হয়ে যাবে", "এভাবে চলতে থাকলে দেশটা রসাতলে যাবে", "… না করলে সর্বনাশ হবে"।
  - "ওরা" মানেই danger, এভাবে কোনো group-কে (religion, ethnicity, language, party) দেখানো; অথবা group-এর "স্বভাব"-কে তাদের reject করার reason বানানো ("ওদের স্বভাব কখনো বদলায় না")।
  - Conspiracy-কে reader-এর জন্য danger হিসেবে দেখিয়ে warning বা demand।
  - ভয়ের ছবি (আগুন, অস্ত্র, রক্ত) + একটা claim বা call to action।
- **কখন এই label দেবেন:** কোনো group নিয়ে negative stereotype-কে argument বানানো; family বা সন্তানের safety নিয়ে ভয় দেখানো; Banglish ("ora ashle desh shesh")।
- **কখন এই label দেবেন না:**
  - নিজের group নিয়ে pride আছে, কিন্তু কোনো threat নেই → `FW`।
  - ছবিতে strong emotion আছে, কিন্তু কোনো idea-র পক্ষে বা বিপক্ষে ভয়ের argument নেই → `TE`।
  - Neutral warning (weather, health, traffic) → `NONE`।
  - শুধু scale নিয়ে বাড়িয়ে বলা, ভয়ের argument নেই → `EM`। খেলা বা everyday কথার অতিরঞ্জন ("অমুক না খেললে দল শেষ") → `EM`।
  - অন্য কারো ধ্বংস চাওয়া বা অভিশাপ ("ওরা ধ্বংস হয়ে যাক") → `FP` নয়, কারণ এতে reader-এর নিজের কোনো danger দেখানো হচ্ছে না।
  - কেউ conspiracy করছে, এমন accusation আছে, কিন্তু reader-এর জন্য threat নেই → `SM`।
- **যেসব label-এর সঙ্গে প্রায়ই আসে:** FW, EM, TE, LL, SM → Section ৪.২ (FP/FW)।
- **Example (বানানো):**
  - ✔ positive: "এই চুক্তি হলে **কাল থেকে আপনার সন্তানও নিরাপদ থাকবে না**, রুখে দাঁড়ান!" → span: "কাল থেকে আপনার সন্তানও নিরাপদ থাকবে না"। *(বানানো)*
  - ✘ negative: "আবহাওয়া অফিস: আগামী তিন দিন উত্তরাঞ্চলে ভারী বৃষ্টির সম্ভাবনা, নিচু এলাকার মানুষ সতর্ক থাকুন।" → `NONE`। *(বানানো)*

### EM (Exaggeration / Minimisation)

- **ID:** EM
- **SemEval parent:** Pathos
- **Evidence type:** text
- **Definition:** কোনো কিছুকে বাস্তবের চেয়ে অনেক বড়, ভালো বা খারাপ করে দেখানো (exaggeration), অথবা important কিছুকে ছোট বা তুচ্ছ করে দেখানো (minimisation); যেমন কোনো accusation-কে "শুধু মজা" বলে উড়িয়ে দেওয়া। এখানে আসল বিষয় হলো amount, degree বা importance নিয়ে একটা claim, শুধু emotional শব্দ নয়। Claim-টা সত্য কি না, তা outside knowledge দিয়ে check করবেন না। বাড়িয়ে বা কমিয়ে বলাটা লেখার ভাষাতেই বোঝা যেতে হবে।
- **কীভাবে চিনবেন:**
  - Topic নিয়ে claim করা absolute শব্দ: "কেউই কিছু করেনি", "এই দেশ আর কোনোদিনই বদলাবে না", "ইতিহাসে সবচেয়ে …"। শুধু শব্দটা থাকা weak clue: real comment-এ সবাই / কখনোই / কেউই-এর ১০টি sample-এর মাত্র ২টি ছিল `EM`।
  - "সেরা" বা "একমাত্র" হওয়ার claim: "সবচেয়ে সেরা", "এসব কাজ একমাত্র ওদের দেশেই সম্ভব"।
  - অবিশ্বাস্য বড় number বা comparison: "কোটি কোটি মানুষ রাস্তায়", "হাজারো ছেলে মারা যাচ্ছে"।
  - ছোট করে দেখানো (minimisation): "শুধু", "সামান্য", "এ আর এমন কী", "মজা করে বলেছি", "এ নিয়ে খবর করার কী আছে"।
  - এমন নরম শব্দ (euphemism), যাতে harm-কে harmless মনে হয় (হয়রানিকে "একটু আধটু মোহাব্বত" বলা)।
  - Opponent-এর accusation উড়িয়ে দেওয়া: "এসব অভিযোগের কোনো মানে নেই"।
- **কখন এই label দেবেন:** বাড়িয়ে বলা ও কমিয়ে বলা, দুটোই; positive exaggeration ("দেশের সবচেয়ে সফল প্রকল্প"); কোনো person বা product-এর সর্বোচ্চ প্রশংসা (সেটা label হলে + `NC`)। যে জিনিসটা নিয়ে exaggeration, সেটাও span-এ রাখুন।
- **কখন এই label দেবেন না:**
  - Degree নিয়ে কোনো claim নেই, শুধু emotional শব্দ → `LL`।
  - Neutral statistics বা comparison ("২০% বেশি") → `NONE`।
  - Request বা greeting-এ "সবাই"-এর সাধারণ ব্যবহার ("সবাই দোয়া করবেন") → কোনো label নয়।
  - "সবাই চায় / সবাই জানে, তাই …" কথাটাকে reason বানানো → `OTHER: Bandwagon`।
  - Topic বদলে accusation এড়িয়ে যাওয়া → `OTHER: Presenting Irrelevant Data (Red Herring)` বা `OTHER: Whataboutism`।
- **যেসব label-এর সঙ্গে প্রায়ই আসে:** LL, NC, SM, FP → Section ৪.৩ (EM/LL)।
- **Example (বানানো):**
  - ✔ positive: "**এমন ধ্বংসযজ্ঞ এই দেশের ইতিহাসে আর কখনো হয়নি!**" → span: পুরো sentence। *(বানানো)*
  - ✔ positive (minimisation): "ও তো **শুধু একটু মজা করেছে**, এ নিয়ে এত হইচই কেন?" → span: "শুধু একটু মজা করেছে"। *(বানানো)*
  - ✘ negative: "গত বছরের তুলনায় এবার ধানের উৎপাদন ২০% বেশি হয়েছে।" → `NONE`। *(বানানো)*

### FW (Flag-Waving)

- **ID:** FW
- **SemEval parent:** Pathos, Logos
- **Evidence type:** text / image
- **Definition:** Reader-এর নিজের group (nation, ethnicity, language, religion, party ইত্যাদি) নিয়ে pride, ভালোবাসা বা স্বার্থের কথা তুলে তাকে কোনো idea বা কাজের পক্ষে (বা বিপক্ষে) নেওয়া। মূল কৌশল হলো "আমরা" identity-টাকেই reason বানানো: "সত্যিকারের দেশপ্রেমিক হলে এটা করবেন"। ছবিতে national বা group symbol (পতাকা, মানচিত্র, শহীদ মিনার) দিয়ে কোনো message-কে support করানো হলে সেটাও `FW`। তবে যে idea বা কাজের জন্য এই আবেদন, সেটা post-এ থাকতেই হবে। শুধু pride-এর শব্দ বা group-এর প্রশংসা `FW` নয় (Piskorski et al., 2023 অনুসারে)।
- **কীভাবে চিনবেন:**
  - "সত্যিকারের বাঙালি / দেশপ্রেমিক / মুসলমান / … হলে …"।
  - "একজন মুসলমান / বাঙালি হিসেবে আমাদের … উচিত"। Real comment-এ "সত্যিকারের দেশপ্রেমিক" form-এর চেয়ে এই religious identity-র form বেশি দেখা গেছে।
  - ১৯৭১ বা মুক্তিযুদ্ধের pride-কে আজকের কোনো demand-এর reason বানানো।
  - "আমাদের ভাষা / মাটি / ধর্ম রক্ষায় …"।
  - পতাকা বা মানচিত্রের ছবি + একটা demand বা call to action।
- **কখন এই label দেবেন:** party pride (party-ও একটা group); religious identity নিয়ে pride; Banglish ("deshpremik hole …", "muslim hisebe amader …")।
- **কখন এই label দেবেন না:**
  - অন্য group সম্পর্কে fear বা prejudice জাগানো → `FP`।
  - National day-র শুভেচ্ছা, সঙ্গে কোনো message নেই → `NONE`।
  - Symbol-টা কোনো person বা party-র সঙ্গে জুড়ে symbol-এর গুণ তাদের ওপর চাপানো → `TE`।
  - শুধু প্রশংসার emotional শব্দ, group identity-র আবেদন নেই → `LL`।
  - কারো জন্য প্রশংসার label ("সত্যিকারের দেশপ্রেমিক ছিলেন উনি") → `NC` (positive), `FW` নয়, কারণ এখানে কোনো কাজের reason দেওয়া হচ্ছে না। Real comment-এ দেশপ্রেমিক / সত্যিকারের / খাঁটি শব্দের ১০টি sample-এর একটিও `FW` ছিল না।
  - Writer নিজের identity-কে credential হিসেবে দেখাচ্ছেন ("আমি মুসলিম হয়ে বলছি …") → `FW` নয়। তবে সেই shared identity-র কারণে reader-কে কিছু করতে বললে `FW`।
  - ব্যঙ্গ করে বলা "চেতনা" → `NC`, `LL` বা `OTHER: Whataboutism`, `FW` নয়। Real comment-এ ১০টি sample-এর ৮টিই ছিল ব্যঙ্গ।
  - কোনো reason ছাড়া "… জিন্দাবাদ" ধরনের slogan → `OTHER: Slogans`।
- **যেসব label-এর সঙ্গে প্রায়ই আসে:** FP, TE, LL, NC → Section ৪.২ (FP/FW), Section ৪.৫ (TE/FW), Section ৪.৭ (NC/FW)। Merge rule-এর (Section ৮) জন্য এদিকে নজর রাখুন।
- **Example (বানানো):**
  - ✔ positive: "**সত্যিকারের দেশপ্রেমিক বাঙালি হলে** এই পণ্য **বর্জন করুন**!" → span: "সত্যিকারের দেশপ্রেমিক বাঙালি হলে … বর্জন করুন"। *(বানানো)*
  - ✔ positive (religious identity): "**একজন মুসলমান হিসেবে আমাদের** সবার অমুক কোম্পানির পণ্য **বর্জন করা উচিত**।" → span: "একজন মুসলমান হিসেবে আমাদের … বর্জন করা উচিত"। *(বানানো)*
  - ✘ negative: "সবাইকে মহান বিজয় দিবসের শুভেচ্ছা।" → `NONE` (greeting, কোনো demand নেই)। *(বানানো)*

### DO (Doubt)

- **ID:** DO
- **SemEval parent:** Ethos
- **Evidence type:** text
- **Definition:** কোনো person, organisation বা information-এর credibility বা competence নিয়ে সন্দেহ ঢুকিয়ে দেওয়া, যাতে reader আর সেটাকে trust না করে। তবে এখানে সরাসরি কোনো moral accusation থাকে না। `DO` প্রায়ই প্রশ্ন হয়ে আসে ("আদৌ কি …?") বা ইঙ্গিতে আসে, কখনো আবার আগের failure মনে করিয়ে দেয়। আসল issue নিয়ে argument না দিয়ে post-টা speaker বা source-কেই অবিশ্বাস্য করে তোলে।
- **কীভাবে চিনবেন:**
  - Rhetorical question, যার উত্তর জানা উদ্দেশ্য নয়: "সত্যিই কি …?", "কতটা বিশ্বাস করা যায়?"
  - Qualification বা judge করার অধিকার নিয়ে প্রশ্ন: "আপনারা কয়জন পরীক্ষা দিয়ে বিচারক হয়েছেন?"
  - Source বা process নিয়ে সন্দেহ: "কে জানে এই জরিপের টাকা কারা দিয়েছে", "যার বিরুদ্ধে অভিযোগ, তদন্তও করছে সে-ই"।
  - কোনো news বা news outlet-কে অবিশ্বাস্য দেখানো: "সব মিথ্যা খবর", "হলুদ সাংবাদিকতা"। কিন্তু কোনো person বা group মিথ্যা বলছে, এমন claim ("ওরা মিথ্যা ছড়াচ্ছে") → `SM` (Section ৪.৪)।
  - গুজবের tone-এ incompetence-এর ইঙ্গিত ("শুনছি ভেতরে নাকি অবহেলা ছিল")।
  - আগের failure মনে করিয়ে দেওয়া: "আগেও তো কথা রাখেননি"।
  - Evidence হিসেবে দেওয়া information বা expertise-এর আগে "তথাকথিত" ("তথাকথিত বিশেষজ্ঞ মতামত")। Person বা group-এর আগে বসলে সাধারণত `NC` (Section ৪.১)।
- **কখন এই label দেবেন:** institution, survey বা news outlet নিয়ে সন্দেহ; কারো competence নিয়ে প্রশ্ন; sarcastic সন্দেহ (Section ২.৯ দেখুন)।
- **কখন এই label দেবেন না:**
  - Moral accusation-কে fact হিসেবে বলা → `SM`।
  - সত্যিই information জানতে চাওয়া প্রশ্ন ("ফর্ম জমার শেষ তারিখ কবে?"; "এটা কি আসল ছবি?") → `NONE`।
  - "তোমরাও তো করেছ" বা "তখন কোথায় ছিলেন?" বলে criticism এড়িয়ে যাওয়া → `OTHER: Whataboutism` (Section ৪.৮)।
- **যেসব label-এর সঙ্গে প্রায়ই আসে:** NC, SM → Section ৪.৪ (DO/SM), Section ৪.৮ (DO/Whataboutism)।
- **Example (বানানো):**
  - ✔ positive: "**যিনি নিজেই তিনবার কথা বদলেছেন, তাঁর এই প্রতিশ্রুতি কতটা বিশ্বাস করা যায়?**" → span: পুরো sentence। *(বানানো)*
  - ✘ negative: "প্রতিবেদনের তথ্যের উৎস জানতে চেয়ে মন্ত্রণালয়ে চিঠি দিয়েছে সংসদীয় কমিটি।" → `NONE` (neutral news)। *(বানানো)*

### TE (Transfer / Strong Emotions; merged, image-driven)

- **ID:** TE
- **SemEval parent:** Ethos, Pathos
- **Evidence type:** image (+ text)
- **Definition:** `TE` মূলত ছবির technique, আর এটা দুইভাবে কাজ করে। **Transfer:** ছবিতে কোনো person, party বা idea-র সঙ্গে একটা symbol বা scene জুড়ে দেওয়া, যাতে symbol-এর ভালো বা খারাপ গুণ ওই target-এর ওপর গিয়ে পড়ে। **Appeal to Strong Emotions:** emotionally strong ছবি দিয়ে reader-কে influence করা। শুধু text দেখে কখনো `TE` দেবেন না; ছবিতে অন্তত একটা box লাগবেই। SemEval এই দুটো technique শুধু ছবির জন্য রাখে, আর দুটোই visual association বা emotion দিয়ে কাজ করে। আলাদা রাখলে প্রতিটির example খুব কম হতো, আলাদা করাও কঠিন হতো। তাই CampNet দুটোকে merge করেছে।
- **কোন sub-type দেবেন:** প্রতিটি `TE` evidence mark দেখে ঠিক করুন। Symbol বা scene তার ভালো বা খারাপ গুণ কোনো target-এর ওপর চাপালে `transfer`। ছবিটা নিজেই strong feeling জাগালে `strong emotion`। দুটোই হলে দুটোই দিন। এতে পরে দরকার হলে merge ফিরিয়ে নেওয়া যাবে, কারণ pilot-এ দুই অংশের α ও count আলাদা করে দেখা যাবে। SemEval-2024-এর English data-য় (subtask 2a) Transfer ছিল ২,২৮৬টি meme-এ, আর Appeal to (Strong) Emotions ৫৩৭টিতে। তাই শুধু Transfer-ও পাঁচ-positive rule পার হতে পারে।
- **কীভাবে চিনবেন:**
  - কারো ছবির পাশে বা ওপরে কোনো symbol বসানো (পতাকা, religious symbol, রক্ত, শিকল, hate symbol)।
  - Colour বা filter দিয়ে emotion তৈরি (রক্তলাল আভা, সাদা-কালো শোকের ছবি)।
  - কাঁদতে থাকা শিশু, আহত মানুষ বা শোকের scene, সঙ্গে কোনো message।
  - সম্মানিত symbol-এর (শহীদ মিনার, জাতীয় স্মৃতিসৌধ) পাশে বসিয়ে কাউকে মহান করে দেখানো।
- **কখন এই label দেবেন:** positive ও negative, দুই ধরনের association; edit করা meme; caption ছাড়া শুধু ছবি দিয়ে message। `cross-modal` tick দিন শুধু তখন, যখন technique-টা শুধু text বা শুধু ছবি দেখে বোঝা যায় না (Section ২.১)।
- **কখন এই label দেবেন না:**
  - Emotion বা ভয় শুধু text-এ → `LL` বা `FP`।
  - Symbol দিয়ে নিজের group-কে জাগানো, কিন্তু কোনো target-এর ওপর গুণ চাপানো নয় → `FW`।
  - সাধারণ, edit না করা news photo, সঙ্গে neutral caption → `NONE`।
  - ছবিতে কাউকে criminal হিসেবে দেখানো (character নিয়ে accusation) → `SM` (`TE`-ও হতে পারে)।
- **যেসব label-এর সঙ্গে প্রায়ই আসে:** FW, FP, SM → Section ৪.৫ (TE/FW)।
- **Example (বানানো):**
  - ✔ positive: ছবি: অমুক নেতার ছবির ওপর রক্তমাখা হাতের ছাপ বসানো, লাল filter; caption: "মনে রাখবেন।" → box: হাতের ছাপ ও নেতার মুখ। *(বানানো)*
  - ✘ negative: ছবি: শহীদ মিনারে ফুল দেওয়ার সাধারণ news photo; caption: "আজ সকালে শ্রদ্ধা নিবেদন করা হয়।" → `NONE`। *(বানানো)*

### OTHER (Other technique)

- **ID:** OTHER
- **SemEval parent:** যে technique-এর নাম দেবেন, তার parent (export script এটা Dimitrov et al., 2024, Fig. 3 থেকে নেবে; annotator বাছবেন না)
- **Evidence type:** any
- **Definition:** Post-এ একটা persuasion technique আছে, কিন্তু ওপরের ৮টার কোনোটার সঙ্গে মেলে না। তখন `OTHER` দিন, আর নিচের list থেকে SemEval technique-এর নাম অবশ্যই দিন। নাম ছাড়া `OTHER` গ্রহণ করা হবে না, কারণ coarse level (Ethos / Pathos / Logos) ওই নাম থেকেই বের করা হয়, আর ৮টার মধ্যে শুধু `FP` ও `FW` Logos-এ পৌঁছায়। নামটা drop-down থেকে বাছুন, নিজে type করবেন না।
- **কীভাবে চিনবেন:**
  - Post-টা স্পষ্টভাবে কোনো opinion বা কাজের দিকে push করছে, কিন্তু ৮টা definition-এর কোনোটাই খাটে না।
  - পরিচিত argument pattern আছে: পাল্টা accusation, slogan, "সবাই করছে", authority-র দোহাই, মাত্র দুটো option।
  - নিচের list-এর কোনো একটা নাম মিলে যাচ্ছে।
- **কখন এই label দেবেন:** নিচের ১৩টা SemEval technique-এর জন্য। Label-এর value হলো SemEval-2021-এর হুবহু label নাম (code font-এ), export script যেটাকে SemEval-2024-এর hierarchy-তে map করে।
  - `Whataboutism`: criticism-এর উত্তর না দিয়ে পাল্টা accusation করা, বা "তখন কোথায় ছিলেন?" বলা। একই issue-তে "তুমিও তো একই কাজ করেছ"-ও এর মধ্যে পড়ে। Criticism এড়াতে "কোথায় ছিলেন / কই ছিলি" বললে সেটাও Whataboutism। তবে কাউকে welcome করতে "এতদিন কোথায় ছিলেন?" বললে নয়।
  - `Slogans`: ছোট, catchy, emotional phrase। পরিচিত chant আলাদা slogan হিসেবে দাঁড়ালে সেটাও এর মধ্যে পড়ে: "… জিন্দাবাদ", "… নিপাত যাক", "… মুর্দাবাদ", "… এর ফাঁসি চাই" (Section ৪.৯)।
  - `Bandwagon`: "সবাই করছে / চায় / জানে, তাই আপনিও করুন" ("সবাই তো এটাই চায়")।
  - `Appeal to authority`: কোনো authority বা famous person বলেছেন, শুধু এই কারণেই কথাটা সত্য বলে দাবি করা।
  - `Glittering generalities (Virtue)`: শুনতে ভালো কিন্তু vague value word (ন্যায়, স্বাধীনতা, উন্নয়ন) দিয়ে কাউকে বা কিছুকে ভালো দেখানো।
  - `Repetition`: পুরো post জুড়ে একই message বারবার বলা। প্রথমটাসহ প্রতিটি repeat mark করুন (Piskorski et al., 2023 অনুসারে)। জোর দিতে একটানে একই শব্দ কয়েকবার বললে ("স্যালুট স্যালুট স্যালুট") → `LL`, Repetition নয়।
  - `Misrepresentation of Someone's Position (Straw Man)`: opponent যা বলেননি, তাঁর কথা বিকৃত করে সেটা দাঁড় করানো, তারপর সেই বিকৃত কথাটাকেই ভুল প্রমাণ করা।
  - `Presenting Irrelevant Data (Red Herring)`: irrelevant topic এনে আসল বিষয় থেকে attention সরানো।
  - `Causal Oversimplification`: একটা complex problem-এর জন্য শুধু একটা কারণ বা একজনকে দায়ী করা ("ঘুষখোরদের কারণেই আজ দেশের এই অবস্থা")। Real comment-এ `OTHER`-এর মধ্যে এই নামটাই সবচেয়ে বেশি পাওয়া গেছে।
  - `Black-and-white Fallacy/Dictatorship`: এমনভাবে দেখানো, যেন মাত্র দুটো option আছে ("হয় আমাদের সাথে, নয় শত্রু")। দোয়ার পরিচিত বাক্য ("আল্লাহ, হয় হেদায়েত দাও নয়তো শাস্তি দাও") এর মধ্যে পড়ে না (Section ২.১১)।
  - `Thought-terminating cliché`: এমন পরিচিত phrase বা প্রবাদ, যা বললে discussion ওখানেই থেমে যায় ("যা হওয়ার তা-ই হবে", "যেই লাউ সেই কদু")।
  - `Reductio ad hitlerum`: কোনো ঘৃণিত group বা person-এর সঙ্গে compare করে বা জুড়ে দিয়ে reader-কে দিয়ে কাউকে reject করানো। ঘৃণিত নামটা শুধু label হিসেবে ব্যবহার হলে `NC` (`NC`-তে রাজাকার rule দেখুন)।
  - `Obfuscation, Intentional vagueness, Confusion`: ইচ্ছা করে কথা অস্পষ্ট রাখা, যাতে reader নিজের মতো করে meaning বানিয়ে নেয়।
- **১৩টা নামের parent** (Dimitrov et al., 2024, Fig. 3; শুধু reporting-এর জন্য):

| OTHER-এর নাম | Parent |
|---|---|
| Whataboutism | Ethos + Logos |
| Slogans | Logos |
| Bandwagon | Ethos + Logos |
| Appeal to authority | Ethos + Logos |
| Glittering generalities (Virtue) | Ethos |
| Repetition | Logos |
| Misrepresentation of Someone's Position (Straw Man) | Logos |
| Presenting Irrelevant Data (Red Herring) | Logos |
| Causal Oversimplification | Logos |
| Black-and-white Fallacy/Dictatorship | Logos |
| Thought-terminating cliché | Logos |
| Reductio ad hitlerum | Ethos |
| Obfuscation, Intentional vagueness, Confusion | Logos |

- **Example কম পাবেন, এটাই স্বাভাবিক:** SemEval-2021-এর meme training data-য় Bandwagon ও Red Herring ছিল মাত্র ১টি করে, আর Repetition ও Obfuscation ৩টি করে।
- **কখন এই label দেবেন না:**
  - ৮টা technique-এর কোনোটা মিললে → সেই ID, `OTHER` নয়।
  - কোনো persuasion technique-ই নেই → `NONE`।
  - কোনো technique-এর নামই দিতে পারছেন না → Section ৪.৬ দেখুন।
  - Threat, violence-এর ডাক বা শুধু গালি → `OTHER` নয় (Section ২.১০)।
- **যেসব label-এর সঙ্গে প্রায়ই আসে:** LL, SM, FW, NC → Section ৪.৬ (OTHER/NONE), Section ৪.৮, Section ৪.৯।
- **Example (বানানো):**
  - ✔ positive: "**ওরাও তো ক্ষমতায় থাকতে একই কাজ করেছিল, তখন কোথায় ছিলেন?**" → `OTHER: Whataboutism`, span: পুরো sentence। *(বানানো)*
  - ✘ negative: "আজ আবহাওয়া খুব সুন্দর, বিকেলে পার্কে হাঁটতে গেলাম।" → `NONE`। *(বানানো)*

### NONE (No technique)

- **ID:** NONE
- **SemEval parent: None**
- **Evidence type:** (evidence লাগে না)
- **Definition:** Post-এ কোনো propaganda technique নেই। News report, neutral information বা announcement, neutral humour, personal বা everyday post, greeting আর advertisement এর মধ্যে পড়ে। `NONE` কখনো অন্য কোনো label-এর সঙ্গে দেওয়া যাবে না। একটা technique-ও পেলে `NONE` বাদ দিন।
- **কীভাবে চিনবেন:**
  - Source-সহ news: "… বলেছেন", "… জানিয়েছে", সঙ্গে date ও place।
  - Information বা announcement: schedule, notice, result।
  - Greeting, দোয়া, personal life-এর update।
  - Page বা creator-কে thanks বা প্রশংসা ("অসাধারণ ভিডিও ভাই"), আর সত্যিই জানতে চাওয়া প্রশ্ন।
  - **Test:** post-টা কি কোনো technique ব্যবহার করে reader-এর opinion বা behaviour বদলাতে চাইছে? না হলে `NONE`।
- **কখন এই label দেবেন:** sensitive topic নিয়ে neutral news; অন্যের propaganda neutral ভাবে quote করা news (Section ২.৮); কাউকে attack করে না এমন neutral humour; কোনো technique ছাড়া শুধু threat বা গালি আছে এমন post (Section ২.১০); fixed phrase (Section ২.১১)।
- **কখন এই label দেবেন না:**
  - যে কোনো একটা technique পেলে → সেই ID (`NONE` বাদ)।
  - Persuasion technique আছে, কিন্তু ৮টার কোনোটা মেলে না → `OTHER` + নাম।
- **যেসব label-এর সঙ্গে প্রায়ই আসে:** কোনোটাই নয় (অন্য কোনো label-এর সঙ্গে আসতে পারে না) → Section ৪.৬ (OTHER/NONE)।
- **Example (বানানো):**
  - ✔ positive: "আগামীকাল সকাল ১০টায় কলেজের পুনর্মিলনী, সব প্রাক্তন শিক্ষার্থী আমন্ত্রিত।" → `NONE`। *(বানানো)*
  - ✘ negative: "এই সরকার জনগণের শত্রু!" → `NONE` নয়; `NC` ("জনগণের শত্রু")। *(বানানো)*

### Coarse level (শুধু reporting-এর জন্য; annotator বাছবেন না)

কোনো post-এর একটা label-ও যদি Ethos, Pathos বা Logos-এ map হয়, তাহলে post-টা সেই level-এ পড়ে। Mapping হয় ওপরের "SemEval parent" field দেখে (`OTHER`-এর বেলায় যে technique-এর নাম দিয়েছেন, তার parent দেখে)। কাজটা script করে।
