## ১. উদ্দেশ্য ও labelling unit

**উদ্দেশ্য।** CampNet দুটো জিনিস record করে: একটা post **কোন কোন persuasion (propaganda) technique** ব্যবহার করছে, আর **প্রতিটি technique-এর evidence কোথায়**। Persuasion technique হলো ভাষা বা psychology-র এমন কৌশল, যা দিয়ে audience-এর বিশ্বাস বা আচরণ বদলানোর চেষ্টা করা হয় (SemEval-এ যে অর্থে ব্যবহৃত)। আমরা label করি post-টা **কীভাবে** persuade করছে। Post-এর claim সত্য কি না, বা তার stance ঠিক কি না, সেটা আমরা judge **করি না**।

**Labelling unit।**

- **Unit = একটা post:** post-এর text + post-এর সব ছবি + ছবির ভেতরের লেখা (corrected) (Section ৬ দেখুন)।
- **Multi-label:** একটা post-এ কয়েকটা technique থাকতে পারে।
- **Evidence rule:** কোনো technique-এর label দিতে হলে তার জন্য **অন্তত একটা evidence** mark করতেই হবে। Evidence নেই তো label-ও নেই।
- **Post-এর label = union:** সব evidence-এ যত label দিয়েছেন, সেগুলো মিলিয়েই post-এর label।
- **NONE:** `NONE` কোনো technique নয়, তাই এর জন্য evidence লাগে না। এটা কখনো অন্য label-এর সঙ্গে দেওয়া যাবে না।
