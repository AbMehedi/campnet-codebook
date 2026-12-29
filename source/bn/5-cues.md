## ৫. Local cue list (Bangladesh context)

Cue শুধু একটা label-এর দিকে **ইঙ্গিত** দেয়। Cue পেলেই "সবসময় X label" নয়। প্রতিবার label-এর definition আর Section ৪ মিলিয়ে নিন।

**Measured** column-এ আছে, real comment-এ cue-টা আসলে কী বোঝাচ্ছিল। BANHADEX ও BD-SHS-এর ৬৬,৬৯৬টি comment থেকে প্রতিটি cue-এর সর্বোচ্চ ১০টি random hit (প্রায় ২৩০ character পর্যন্ত লম্বা comment) নিয়ে হাতে check করা হয়েছে। সংখ্যাগুলো থেকে শুধু একটা ধারণা পাওয়া যায়: sample ছোট, এগুলো comment, page post নয়, আর check করেছেন একজন annotator। এগুলো শুধু example। এর ওপর ভরসা না করে নিজের judgement-এ label দিন।

| Cue | Example (Bangla + Banglish) | কোন label হতে পারে | Measured (v0.2) | সাবধান |
|---|---|---|---|---|
| Political label | রাজাকার, দালাল, দেশদ্রোহী, ফ্যাসিস্ট, স্বৈরাচার · razakar, dalal, deshdrohi | NC; verb form-এ ("দালালী করে") SM | রাজাকার: label ৯/১০ · দালাল: label ৯/১০, accusation ১/১০ · স্বৈরাচার/ফ্যাসিস্ট: label ৯/১০ | News-এ quote করা হলে → NONE; ১৯৭১-এর historical description → NONE; সরাসরি comparison → OTHER: Reductio ad hitlerum |
| "তথাকথিত" | তথাকথিত | NC (information বা expertise-এর আগে DO) | label ৬/৭ |  |
| ১৯৭১ / মুক্তিযুদ্ধের reference | মুক্তিযুদ্ধ, ’৭১, মুক্তিযুদ্ধের চেতনা, শহীদ, হানাদার · ekattor, muktijuddho | FW, FP; sarcastic "চেতনা" → NC / LL / OTHER: Whataboutism | চেতনা: sarcastic ৮/১০, FW ০/১০ | মহান মুক্তিযুদ্ধ ও বীর মুক্তিযোদ্ধা fixed phrase (Section ২.১১) |
| Identity-কে reason বানানো | "মুসলমান / মুসলিম হিসেবে … উচিত", "… হয়ে … পক্ষে যাবো" · "muslim hisebe" | FW | Identity phrase-এর hit-এ FW ৩/১০ | Writer-এর নিজের credential ("আমি মুসলিম হয়ে বলছি") ≠ FW |
| দেশপ্রেমের প্রশংসার শব্দ | দেশপ্রেমিক, সত্যিকারের, খাঁটি | NC (positive) | FW ০/১০ · label ৫/১০ · সাধারণ শব্দ ৫/১০ | Group identity দিয়ে কোনো কাজকে justify করলে তবেই FW (Section ৪.৭) |
| Religious framing | ঈমানী দায়িত্ব, ধর্ম রক্ষা, "… বিদ্বেষী", "নাস্তিক" (label হিসেবে) · imani dayitto | FP, FW, TE (label হলে NC) | - | Religious greeting, উপদেশ বা দোয়ার পরিচিত বাক্য ≠ propaganda (Section ২.১১) |
| গুজবের tone (rumour framing) | শোনা যাচ্ছে, জানা গেছে, সূত্র জানায়, নাম প্রকাশে অনিচ্ছুক, ভেতরের খবর · shona jacche | DO (incompetence), SM (moral fault) | rare: ১৩টি hit · ইঙ্গিত ৪/১০ | আসল news-এও "জানা গেছে" লেখা হয় |
| Conspiracy | ষড়যন্ত্র | SM; danger + demand থাকলে তবেই FP | SM ৯/১০ · FP ১/১০ | Neutral security news → NONE |
| দেশ বিক্রি | দেশ বিক্রি | SM; future threat হলে FP | SM ৩/৫ · FP ১/৫ · NC ১/৫ |  |
| "এটা হলে ওটা হবে" ধরনের threat | "… ক্ষমতায় আসলে …", "এভাবে চলতে থাকলে দেশটা রসাতলে যাবে", "দেশ শেষ" · deshta shesh | FP; খেলা বা everyday কথার অতিরঞ্জনে EM | FP ৫/১০ · EM ১/১০ | অন্যের ধ্বংস চাওয়া বা অভিশাপ ≠ FP |
| National symbol | পতাকা, মানচিত্র, শহীদ মিনার, জাতীয় স্মৃতিসৌধ | FW, TE | (text-এ test করা যায় না) | National day-র সাধারণ greeting card → সাধারণত NONE |
| Foreign power | "অমুক দেশের দালাল", "বিদেশি প্রভু" | NC, SM, FP | - | Diplomatic news → NONE |
| Absolute / universal শব্দ | সবাই, কেউই না, কখনোই, "ইতিহাসে প্রথম" · shobai, kokhonoi na | EM; "সবাই জানে / চায়" হলে OTHER: Bandwagon | EM ২/১০ · Bandwagon ২/১০ · সাধারণ ব্যবহার ৬/১০ | Number দিয়ে neutral comparison → NONE |
| পাল্টা প্রশ্ন (counter-question) | "তখন কোথায় ছিলেন?", "কই ছিলি?", "ওরা করলে দোষ নেই?" | OTHER: Whataboutism (criticism এড়ানো না হলে DO, Section ৪.৮) | Whataboutism ৮/১০ | Welcome করতে "এতদিন কোথায় ছিলেন?" → কোনো label নয় |
| Chant formula | "… জিন্দাবাদ", "… নিপাত যাক", "… মুর্দাবাদ", "… এর ফাঁসি চাই", slogan hashtag | OTHER: Slogans (ভেতরে label থাকলে + NC) | Slogans ৯/১০ | Rally-র news-এ quote করা হলে → NONE |
| হয় এটা, নয় ওটা (either-or) | "হয় … নয়তো / নইলে" | OTHER: Black-and-white Fallacy/Dictatorship | B&W ০/৭ · দোয়ার পরিচিত বাক্য ৪/৭ | দোয়া ("হয় হেদায়েত দাও নয়তো …") B&W নয় |
| Irony-র cue | বাহ, আহা! আহা!, প্রশংসার পরে হাসির emoji, একের পর এক ব্যর্থতার কথার পরে "… সোনার বাংলাদেশ!" | LL (ironic), DO, NC (Section ২.৯) | - |  |
| Fixed phrase | মহান আল্লাহ, মহানবী, বীরশ্রেষ্ঠ, বীর মুক্তিযোদ্ধা, মহান বিজয় দিবস | কোনো label নয় (Section ২.১১) | মহান: ৫৯% ব্যবহার ধর্মীয় সম্মান বোঝাতে | Ironic ভাবে ব্যবহার হলে আবার evidence |
