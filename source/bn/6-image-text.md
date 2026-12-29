## ৬. ছবির text (OCR) correction-এর নিয়ম

Correction **mandatory**, আর এটা হবে annotation-এর **আগে**। প্রতিটি ছবি একজন annotator correct করবেন। Pilot-এ maintainer প্রতিটি correction check করবেন, তারপর তিনজন annotator-ই সেই একই checked text label করবেন।

**OCR correction-এর process**

- Coordinator annotation-এর আগেই OCR text তৈরি করে রাখবেন। আপনি সেটা মূল ছবির সঙ্গে মিলিয়ে এমনভাবে correct করবেন, যাতে text আর ছবি হুবহু মেলে।
- **Method** (প্রতিটি ছবিতে required):
  - `Machine text was correct (no change)`: আপনি কিছুই বদলাননি।
  - `Edited the machine text`: আপনি কিছু অংশ ঠিক করেছেন।
  - `Retyped from scratch`: machine text বাদ দিয়ে পুরোটা নতুন করে type করেছেন। ঠিক করতে যে সময় লাগবে, নতুন করে type করলে তার চেয়ে কম লাগলে এটা করুন; যেমন বেশির ভাগ line ভুল বা উল্টাপাল্টা order-এ থাকলে।
- যেটাই করুন, মূল machine text record-এ থেকে যাবে।

**Text লেখার নিয়ম**

- **Goal:** text যেন ছবির সঙ্গে **হুবহু** মেলে। যা লেখা আছে তা-ই লিখুন, poster কী বোঝাতে চেয়েছেন তা নয়।
- **Poster-এর নিজের বানান বা grammar-এর ভুল ঠিক করবেন না।** শুধু OCR-এর ভুল ঠিক করুন (যেখানে OCR ছবির লেখা ভুল পড়েছে)।
- **Line break:** ছবিতে যেখানে line ভেঙেছে, আপনিও সেখানেই ভাঙুন।
- **Reading order:** ওপর থেকে নিচে, বাঁ থেকে ডানে।
  - Column থাকলে: প্রথম column পুরো শেষ করে তারপর পরেরটা।
  - Speech bubble বা আলাদা text box থাকলে: ওপর থেকে নিচে, বাঁ থেকে ডানে; প্রতিটি bubble বা box নতুন line-এ, আর দুটো box-এর মাঝে একটা খালি line।
- **Mixed script:** বাংলা লেখা বাংলা অক্ষরে, English লেখা English-এ, আর Banglish যেমন আছে তেমনই (Roman অক্ষরে) type করুন। সংখ্যা ছবিতে যে digit-এ আছে (বাংলা বা English), সেভাবেই লিখুন।
- **পড়া যাচ্ছে না, এমন অংশ:** প্রতিটি অস্পষ্ট শব্দ বা অংশের জায়গায় `[unclear]` লিখুন (English অক্ষরে, square bracket-সহ)। **Guess করবেন না।**
- **কী skip করবেন, কী রাখবেন:**
  - Skip করুন: watermark, page-এর logo বা নাম, timestamp, screenshot-এর UI text (Like / Share / Comment button, battery, phone-এর ঘড়ি)।
  - রাখুন: screenshot-এর *content* (screenshot করা post-এর text, news headline)।
- **ছবিতে কোনো text নেই:** text field খালি রেখে `No text in this image` tick দিন।
- **Unicode:** সাধারণ বাংলা keyboard (Avro / OpenBangla) দিয়ে Unicode বাংলায় type করুন।
