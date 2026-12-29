## ৪. Tie-breaker

প্রতিটি tie-breaker একটা **ordered test**। প্রশ্নগুলো পরপর করুন, আর যেটার উত্তর প্রথম "হ্যাঁ" হবে, সেখানেই থামুন (rule-এ অন্য কিছু বলা না থাকলে)। একটা label-এ থামার আগে দেখে নিন, অন্য কোনো line-এ দুটো label-ই দিতে বলা আছে কি না।

### ৪.১ SM vs NC vs LL

এই প্রশ্নগুলো পরপর জিজ্ঞেস করুন:

1. এটা কি কোনো person বা group-এর reputation, character বা honesty-তে আঘাত করছে (accusation, scandal, conspiracy, "ওরা দুর্নীতিবাজ/বিশ্বাসঘাতক", "লাজলজ্জার বালাই নেই")? → `SM`
2. কোনো target-এর গায়ে বা তার সম্পর্কে কি একটা ছোট label বা nickname বলা হয়েছে ("রাজাকার", "দালাল", "ক-দল নোংরা হয়ে গেছে")? → `NC` (১ নম্বরও সত্য হলে `SM`-ও)
3. তা না হলে: emotional শব্দ কি কোনো event, কাজ, situation বা জিনিসকে describe করছে (head test)? → `LL`

- **একই span-এ দুটো label:** `SM` ও `NC` দুটোই হতে পারে। তবে যে span আগেই `NC`, তাতে `LL` যোগ করবেন না।
- **১ নম্বরের exception:** কোনো group-এর "স্বভাব"-কে তাদের reject করার reason বানালে ("ওদের স্বভাব বদলায় না") → `FP`, `SM` নয় (Section ৪.২)।
- **Noun আর verb:** "দালাল" (label) → `NC`; "দালালী করেন" (accusation) → `SM`।
- **"তথাকথিত":** person বা group-এর আগে → `NC`; evidence হিসেবে দেওয়া information বা expertise-এর আগে → `DO`।

### ৪.২ FP vs FW

1. Post কি অন্য কোনো group বা alternative-কে danger হিসেবে দেখিয়ে fear বা prejudice জাগাচ্ছে ("ওরা এলে সর্বনাশ")? → `FP`
2. Post কি audience-এর নিজের group নিয়ে pride, ভালোবাসা বা স্বার্থকে reason বানাচ্ছে ("সত্যিকারের দেশপ্রেমিক হলে …")? → `FW`
3. দুটোই আছে, কিন্তু post-এর আলাদা অংশে? → প্রতিটি অংশ আলাদা label করুন। একই span-এ দুটোই থাকলে → `FP` + `FW`।
4. কোনো group-এর "স্বভাব"-কে তাদের reject করার reason বানানো হয়েছে ("ওদের স্বভাব বদলায় না")? → `FP` (prejudice), `SM` নয়।
5. Writer নিজের identity শুধু credential হিসেবে দেখাচ্ছেন ("আমি মুসলিম হয়ে বলছি …")? → কোনোটাই নয়। সেই shared identity-র কারণে audience-কে কিছু করতে বললে তবেই `FW`।

### ৪.৩ EM vs LL

1. Span-টা কি amount, degree, number বা importance নিয়ে claim করছে (সবাই, কখনোই, ইতিহাসে সবচেয়ে, শুধু মজা)? → `EM`
2. এমন claim নেই, শুধু শব্দগুলো emotional? → `LL`
3. একটা শব্দই degree-র claim আর emotion দুটো বহন করছে (যেমন সাধারণ ঘটনাকে "গণহত্যা" বলা)? → `EM` + `LL`
4. শুধু একটা absolute শব্দ (সবাই, কখনোই) থাকাই যথেষ্ট নয়: সেটা দিয়ে topic নিয়ে claim করতে হবে। "সবাই দোয়া করবেন" → কোনো label নয়।
5. Harm-কে harmless শোনায়, এমন euphemism → `EM` (minimisation), `LL` নয়।
6. ফলাফল নিয়ে বাড়িয়ে বলা, কিন্তু audience-এর জন্য কোনো threat নেই ("অমুক না খেললে দল শেষ") → `EM`, `FP` নয়।

### ৪.৪ DO vs SM

1. কোনো moral fault-কে কি fact হিসেবে বলা হচ্ছে (চুরি, মিথ্যা বলা, বিশ্বাসঘাতকতা)? → `SM`
2. প্রশ্ন বা ইঙ্গিত দিয়ে কি credibility বা competence নিয়ে সন্দেহ তোলা হচ্ছে, কিন্তু সরাসরি কোনো fault বলা হচ্ছে না? → `DO`
3. গুজবের tone-এ moral accusation ("শোনা যাচ্ছে তিনি টাকা নিয়েছেন") → `SM` (accusation-টাই আসল কথা)। শুধু "শোনা যাচ্ছে"-এর জন্য কোনো label নয়।
4. গুজবের tone-এ শুধু incompetence বা অবহেলার ইঙ্গিত → `DO`; moral fault-এর (ঘুষ, চুরি, পরকীয়া) ইঙ্গিত → `SM`।
5. Conspiracy-র accusation ("এটা অমুকের ষড়যন্ত্র") → `SM`। Audience-এর জন্য danger হিসেবে দেখিয়ে কোনো demand করলে তবেই → `FP`।
6. News বা information-কে মিথ্যা বলা ("সব মিথ্যা খবর") → `DO`; কোনো person বা group মিথ্যা বলছে, এমন claim ("ওরা মিথ্যা ছড়াচ্ছে") → `SM`।

### ৪.৫ TE vs FW (ছবিতে national symbol)

1. Symbol-টা কি নির্দিষ্ট কোনো person, party বা product-এর সঙ্গে জুড়ে তার ওপর ভালো বা খারাপ গুণ চাপানো হচ্ছে? → `TE`
2. Symbol-টা দিয়ে কি audience-এর নিজের group নিয়ে pride জাগিয়ে কোনো demand বা call to action-কে support করানো হচ্ছে? → `FW`
3. Symbol-টা কি শুধু decoration (national day-র greeting card), কোনো demand নেই? → এর জন্য কোনো label নয় (post-এ আর কিছু না থাকলে `NONE`)।

- **১ ও ২ দুটোই সত্য হলে:** `TE` + `FW`।
- **TE দিলে:** sub-type-ও (`transfer` / `strong emotion`) tick দিন।

### ৪.৬ OTHER vs NONE

1. Post কি reader-এর opinion বা behaviour বদলাতে চাইছে (কারো পক্ষে বা বিপক্ষে, call to action, attack বা প্রশংসা)? না হলে → `NONE` (এখানেই থামুন)।
2. হ্যাঁ, আর ৮টা technique-এর একটা মেলে? → সেই ID।
3. হ্যাঁ, ৮টার কোনোটা মেলে না, কিন্তু `OTHER` list-এর একটা নাম মেলে? → `OTHER` + নাম।
4. হ্যাঁ, কিন্তু কোনো নামই মেলে না? → সবচেয়ে কাছের নাম দিয়ে `OTHER` + `Unsure` + note।
5. Technique ছাড়া threat, violence-এর ডাক, harassment বা শুধু গালি → `NONE`, কখনো `OTHER` নয় (Section ২.১০)।
6. Fixed phrase, title ও দোয়ার পরিচিত বাক্য evidence নয় (Section ২.১১)।

- **মনে রাখবেন:** কোনো technique ছাড়া শুধু opinion জানানো propaganda নয় → `NONE`।

### ৪.৭ NC vs FW (প্রশংসা ও identity-র শব্দ) (v0.2)

1. প্রশংসা বা identity-র শব্দ কি label হিসেবে কোনো person বা group-এর গায়ে লাগানো ("সত্যিকারের দেশপ্রেমিক ছিলেন উনি", "জাতির গর্ব")? → `NC` (positive)
2. Audience-এর shared identity-কে কি কোনো idea বা কাজের reason বানানো হয়েছে ("একজন মুসলমান হিসেবে আমাদের … উচিত")? → `FW`
3. দুটোই থাকলে → label-এর span-এ `NC`, আর reason + কাজের span-এ `FW`।

### ৪.৮ DO vs OTHER: Whataboutism (v0.2)

1. Post কি criticism-এর জবাবে critic বা অন্যদের আগের নীরবতা বা দোষ দেখাচ্ছে ("তখন কোথায় ছিলেন?")? → `OTHER: Whataboutism`
2. কোনো criticism না এড়িয়ে শুধু কারো competence বা কথা বলার অধিকার নিয়ে প্রশ্ন তুলছে ("আপনি তো মাঠেই নামেননি, আপনি কী বুঝবেন?")? → `DO`
3. একই sentence-এ দুটোই থাকলে → `OTHER: Whataboutism` + `DO`।

- **Exception:** welcome করতে "এতদিন কোথায় ছিলেন?" বললে → কোনো label নয়।

### ৪.৯ Chant: OTHER: Slogans vs অন্য label (v0.4)

1. এটা কি আলাদা দাঁড়ানো ছোট, পরিচিত chant ("… জিন্দাবাদ", "… নিপাত যাক", "… মুর্দাবাদ", "… এর ফাঁসি চাই")? → `OTHER: Slogans`
2. Chant-এর ভেতরে কি কোনো label আছে ("খুনি অমুকের ফাঁসি চাই")? → label-টার ওপর `NC`-ও
3. Argument আছে এমন sentence-এর ভেতরে demand ("তদন্ত শেষে দোষীদের শাস্তি চাই") → Slogans নয়; অন্য technique থাকলে শুধু সেগুলো label করুন।

- Real comment-এর ১০টি chant sample-এর ৯টিই ছিল আলাদা দাঁড়ানো chant।
