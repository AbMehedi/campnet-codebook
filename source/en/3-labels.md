## 3. Labels (one block per technique)

Every block has the same fields in the same order. **Evidence type** says where evidence for this technique usually is. **Often co-occurs with** points to the tie-breaker that separates the labels.

### LL (Loaded Language)

- **ID:** LL
- **SemEval parent:** Pathos
- **Evidence type:** text
- **Definition:** Using words or phrases with a strong positive or negative emotional charge to make the audience feel strongly about an event, act, decision, situation or thing. The words are not a label attached to a specific person or group (that is `NC`). The same content could have been said in neutral words; the emotional wording was chosen to influence.
- **One-sentence definition (for the paper):** Using words or phrases with a strong positive or negative emotional charge, chosen to sway the audience rather than to describe (adapted from Dimitrov et al., 2021; Piskorski et al., 2023).
- **How to spot it:**
  1. Find a candidate. A cue word is only a candidate; check steps 2–4 every time.
     - Strong adjectives or nouns: জঘন্য *(disgusting)*, নির্লজ্জ *(shameless)*, বর্বর *(barbaric)*, ঐতিহাসিক *(historic)*, মহান *(great)*, অপূর্ব *(wonderful)*.
     - Emotive verbs, metaphors and idioms: "দেশটাকে গিলে খাচ্ছে" *(they are swallowing the country)*, "রক্ত ঝরছে" *(blood is flowing)*, "গায়ে কাঁটা দেওয়া" *(giving goosebumps)*.
     - Interjections: ছিঃ, হায়রে, আফসোস, ধিক্কার; praise interjections: সাব্বাশ, স্যালুট.
     - Stacked punctuation: "!!!", stacked dandas "।।।".
  2. **Head test:** what does the word describe? An event, act, decision, situation or thing → `LL`. A person or group, or a noun standing for one → `NC` (Section 4.1).
  3. **Substitution test:** replace the word with a neutral one. Same *information*, less *emotion* → `LL`. If the *information* changes, the word is descriptive → not LL.
  4. **Influence test:** is the reader pushed to judge something? If the text only reports the writer's own feeling, a joke, surprise or thanks → not LL.
- **Charge:** An LL span can be positive, negative or ironic. Not recorded in the first pilot; it may be added in the re-pilot.
- **Includes:**
  1. positive loaded words ("ঐতিহাসিক বিজয়" *historic victory*);
  2. praise used to mock and ironic stock phrases (Section 2.9; charge = negative);
  3. praise of harm ("দারুণ মার হয়েছে" *that was a great beating*);
  4. a list of loaded phrases about a situation;
  5. Banglish and English loaded words inside Bangla posts ("joghonno", "nirlojjo", "chi chi");
  6. a first-person feeling offered as a verdict on a target ("শুনলেই গায়ে কাঁটা দেয়" *I get goosebumps whenever I hear it*, said in praise of a speech).
- **Excludes (not this):**
  1. A label or nickname attached to a person or group, positive or negative → `NC`.
  2. A claim about size, amount or importance ("the biggest in history") → `EM` (both, if the word also carries emotion; Section 4.3). A euphemism that plays harm down → `EM` (minimisation).
  3. An accusation about someone's character or honesty → `SM`.
  4. A chant ("… জিন্দাবাদ") → `OTHER: Slogans`.
  5. Fixed phrases, titles, names and literal uses → no label (Section 2.11).
  6. Personal feelings, jokes, surprise or thanks with no attempt to influence ("I feel very sad today", "অসাধারণ ভিডিও ভাই" *great video, brother*) → `NONE`.
  7. Someone else's emotional words quoted neutrally, or only mentioned → `NONE` (Section 2.8).
- **Often co-occurs with:** NC, EM, SM → Section 4.1 (SM/NC/LL), Section 4.3 (EM/LL).
- **Invented illustration:**
  1. ✔ positive: "কী ভয়ংকর লজ্জার সিদ্ধান্ত! এমন **জঘন্য** কাজ মানুষ মেনে নেবে না।" *(What a terribly shameful decision! People will not accept such a disgusting act.)* → span: "জঘন্য" (and "ভয়ংকর লজ্জার"). *(invented)*
  2. ✔ positive (ironic): "দুই বছরে তিনবার ভাড়া বাড়ল, **বাহ, কী উন্নয়ন!**" *(Fares went up three times in two years, wow, what development!)* → span: "বাহ, কী উন্নয়ন!"; charge negative. *(invented)*
  3. ✘ negative: "সরকার আজ নতুন বাজেট ঘোষণা করেছে।" *(The government announced the new budget today.)* → `NONE`: no loaded words. *(invented)*
  4. ✘ negative (trap): "সংস্কারের অভাবে **ঐতিহাসিক** জমিদারবাড়িটি ভেঙে পড়ছে।" *(The historic manor house is crumbling for lack of repair.)* → no LL: "ঐতিহাসিক" means *old* here (Section 2.11). *(invented)*

### NC (Name Calling / Labelling)

- **ID:** NC
- **SemEval parent:** Ethos
- **Evidence type:** text (image possible)
- **Definition:** Attaching a short label, title or nickname to a person or group so that the audience hates or fears the target, or loves and praises it, without being given reasons. The label is usually a noun or adjective phrase, not a full argument or accusation. Flattering labels ("the saviour of the nation") also count. Insults and slurs used as labels count too.
- **One-sentence definition (for the paper):** Attaching a short label, epithet or nickname to a person or group so that the audience fears, hates, loves or praises the target (adapted from Dimitrov et al., 2021; Piskorski et al., 2023).
- **How to spot it:**
  - Target + label: "ওই দালালগুলো" *(those stooges)*, "দেশদ্রোহীর দল" *(a gang of traitors)*, "স্বৈরাচার অমুক" *(autocrat X)*.
  - A label said *about* a target: "ক-দল এখন নোংরা হয়ে গেছে" *(Party A has become filthy)*, "আমরা জাতি হিসেবে নির্লজ্জ" *(we are shameless as a nation)*. The head is a group, so `NC`, not `LL`.
  - Praise labels and praise metaphors used as labels: "জাতির গর্ব" *(pride of the nation)*, "আশার আলো" *(light of hope)*, "সত্যিকারের দেশপ্রেমিক" *(a true patriot)*.
  - Mocking labels and sarcastic coinages: "চেতনাবাজ", "'বীর' অফিসার" *(the 'brave' officer)*.
  - "তথাকথিত" *(so-called)* + a person or group: "তথাকথিত বুদ্ধিজীবী" *(so-called intellectual)*. In real comments, 6 of 7 uses of তথাকথিত were labels like this.
  - A distorted name or mocking nickname; a label in quotation marks: 'উন্নয়নের কারিগর' *('architect of development')*.
  - A label written over a person's picture: mark a span in the corrected image text.
- **Includes:** positive labels; Banglish labels ("razakar", "dalal"); labels for groups (party, profession, religion, ethnicity, nation); insults and slurs used as labels; a run of labels as one span (Section 2.2). Include the quotation marks in the span.
- **Excludes (not this):**
  - A full accusation of wrongdoing or bad character → `SM` (if a label is also present: `NC` + `SM`). The noun "দালাল" *(stooge)* is `NC`; the verb phrase "দালালী করেন" *(you act as a stooge)* is an accusation → `SM`.
  - An emotional word that is not attached to a target → `LL`.
  - A neutral description ("the party's general secretary", "the minister") → `NONE`.
  - An official title or honorific (বীরশ্রেষ্ঠ, বীর মুক্তিযোদ্ধা) → no label (Section 2.11).
  - An explicit *comparison* to a hated historical group ("they act just like the occupation army") → `OTHER: Reductio ad hitlerum. Rule` for রাজাকার:
    - used as a label for a present-day person or group ("নব্য রাজাকার", "রাজাকারের দল") → `NC`;
    - an explicit comparison ("রাজাকারদের মতোই আচরণ" *behaving just like the razakars*) → `OTHER: Reductio ad hitlerum`;
    - a historical description of 1971 collaborators → `NONE`.
  - A threat or insult with no label in it → not `NC` (Section 2.10).
  - A label quoted neutrally in a news report, or only mentioned → `NONE` (Section 2.8).
- **Often co-occurs with:** SM, LL, DO, EM → Section 4.1 (SM/NC/LL), Section 4.7 (NC/FW).
- **Invented illustration:**
  - ✔ positive: "ওই **দালালগুলো** আবার মাঠে নেমেছে।" *(Those stooges are back on the streets.)* → span: "দালালগুলো". *(invented)*
  - ✔ positive (praise): "**জাতির আশার আলো** অমুক নেতা আজ এলাকায় আসছেন।" *(Leader X, the nation's light of hope, is visiting the area today.)* → span: "জাতির আশার আলো". *(invented)*
  - ✘ negative: "সমাবেশে এক বক্তা প্রতিপক্ষকে 'দালাল' বলেছেন বলে জানিয়েছেন আমাদের প্রতিবেদক।" *(Our reporter says a speaker at the rally called opponents 'stooges'.)* → `NONE`: neutral report (Section 2.8). *(invented)*

### SM (Smears)

- **ID:** SM
- **SemEval parent:** Ethos
- **Evidence type:** text / image
- **Definition:** Making strong negative claims or insinuations about the moral character, honesty or reputation of a person or group, such as accusations of corruption, betrayal or crime, so that the audience stops trusting or respecting them. Whether the claim is true does not matter. The claim is usually a sentence or clause, but it can also be made with an image (e.g. editing someone to look like a criminal).
- **One-sentence definition (for the paper):** Attacking the reputation, moral character or honesty of a person or group through negative claims or insinuation, regardless of whether the claims are true (adapted from Dimitrov et al., 2021; Piskorski et al., 2023).
- **How to spot it:**
  - Accusations: "জনগণের টাকা মেরে খেয়েছে" *(they stole the people's money)*, "দেশ বিক্রি করে দিয়েছে" *(they sold out the country)*.
  - Conspiracy accusations: "এটা অমুক দেশের ষড়যন্ত্র" *(this is country X's conspiracy)*, "তাকে ফাঁসানোর ষড়যন্ত্র চলছে" *(there is a plot to frame him)*. In real comments, 9 of 10 sampled uses of ষড়যন্ত্র were accusations like these, not fear appeals.
  - Attacks on moral character without a label: "লাজলজ্জার বালাই নেই" *(they have no shame at all)*, "আবার ভণ্ডামি শুরু হয়েছে" *(the hypocrisy has started again)*.
  - Generalising a group as dishonest: "ওরা সবাই চোর" *(they are all thieves)*.
  - Hints of scandal or secret deals, including rumour framing ("পর্দার আড়ালে টাকার লেনদেন হয়েছে" *money changed hands behind the curtain*).
  - Images: someone edited into handcuffs, a prison or next to sacks of money (draw a box).
- **Includes:** accusations stated as fact; accusations framed as rumour ("শোনা যাচ্ছে তিনি টাকা নিয়েছেন" *it is heard that he took money*; see Section 4.4); conspiracy accusations; attacks on individuals and on groups; Banglish.
- **Excludes (not this):**
  - Questioning credibility or competence without a moral accusation → `DO`.
  - Only a short label, no accusation → `NC`.
  - Only a counter-accusation of the "you did the same" kind → `OTHER: Whataboutism`.
  - Blaming one person or group as the single cause of a complex problem ("ওর জন্যই সব হয়েছে" *it all happened because of her*) → `OTHER: Causal Oversimplification` (+ `SM` if a moral fault is also stated).
  - A conspiracy presented as a danger to the audience, with a demand ("সাবধান, দেশ দখলের ষড়যন্ত্র চলছে, রুখে দাঁড়ান" *beware, there is a plot to seize the country; stand up*) → `FP` (+ `SM` if someone is accused).
  - A neutral report of a court case or investigation → `NONE`.
- **Often co-occurs with:** NC, DO, LL, EM → Section 4.1 (SM/NC/LL), Section 4.4 (DO/SM).
- **Invented illustration:**
  - ✔ positive: "ক-দলের নেতারা **জনগণের টাকা মেরে বিদেশে বাড়ি করেছে**।" *(Party A's leaders stole the people's money and built houses abroad.)* → span: "জনগণের টাকা মেরে বিদেশে বাড়ি করেছে". *(invented)*
  - ✘ negative: "অমুক কর্মকর্তার বিরুদ্ধে দুর্নীতির মামলা হয়েছে বলে আদালত সূত্রে জানা গেছে।" *(Court sources say a corruption case has been filed against Official X.)* → `NONE`: neutral report. *(invented)*

### FP (Appeal to Fear / Prejudice)

- **ID:** FP
- **SemEval parent:** Pathos, Logos
- **Evidence type:** text / image
- **Definition:** Raising fear, panic or prejudice against a group in the audience in order to win support for, or rejection of, an idea, party or decision. Fear words alone are not enough: it must be clear what the post wants the reader to accept or do because of the fear. This may be implied: "ওরা এলে সর্বনাশ" *(if they come, we are ruined)* is `FP`, because it clearly means "do not support them". The threat can be in the text, in the image, or in both together.
- **One-sentence definition (for the paper):** Seeking support for, or rejection of, an idea by stirring fear of an alternative or by drawing on prejudice against a group (adapted from Dimitrov et al., 2021; Piskorski et al., 2023).
- **How to spot it:**
  - Conditional threats about the future: "… ক্ষমতায় আসলে দেশ জাহান্নাম হয়ে যাবে" *(if … come to power, the country will become hell)*, "এভাবে চলতে থাকলে দেশটা রসাতলে যাবে" *(if this goes on, the country will go to ruin)*, "… না করলে সর্বনাশ হবে".
  - Showing "them" (a religion, ethnicity, language group or party) as a danger, or stating a group's "nature" as a reason to reject it ("ওদের স্বভাব কখনো বদলায় না" *their nature never changes*).
  - A conspiracy presented as a danger to the audience, with a demand or warning.
  - Frightening images (fire, weapons, blood) combined with a claim or call to act.
- **Includes:** negative stereotypes about a group used as an argument; fear for one's family or children; Banglish ("ora ashle desh shesh" *if they come, the country is finished*).
- **Excludes (not this):**
  - Pride in one's own group with no threat → `FW`.
  - An image with strong emotion but no fear-based argument for or against an idea → `TE`.
  - Neutral warnings (weather, health, traffic) → `NONE`.
  - An exaggerated claim about scale with no fear-based argument → `EM`. Sports and everyday hyperbole ("অমুক না খেললে দল শেষ" *without X the team is finished*) → `EM`.
  - A wish or curse about a third party ("ওরা ধ্বংস হয়ে যাক" *may they be destroyed*) → not FP: no danger to the audience.
  - An accusation that someone is conspiring, with no threat to the audience → `SM`.
- **Often co-occurs with:** FW, EM, TE, LL, SM → Section 4.2 (FP/FW).
- **Invented illustration:**
  - ✔ positive: "এই চুক্তি হলে **কাল থেকে আপনার সন্তানও নিরাপদ থাকবে না, রুখে** দাঁড়ান!" *(If this deal goes through, from tomorrow even your children won't be safe, stand up against it!)* → span: "কাল থেকে আপনার সন্তানও নিরাপদ থাকবে না". *(invented)*
  - ✘ negative: "আবহাওয়া অফিস: আগামী তিন দিন উত্তরাঞ্চলে ভারী বৃষ্টির সম্ভাবনা, নিচু এলাকার মানুষ সতর্ক থাকুন।" *(Met office: heavy rain likely in the north for three days; people in low-lying areas should be careful.)* → `NONE`. *(invented)*

### EM (Exaggeration / Minimisation)

- **ID:** EM
- **SemEval parent:** Pathos
- **Evidence type:** text
- **Definition:** Making something look far bigger, better or worse than it is (exaggeration), or making something important look small or trivial (minimisation), e.g. dismissing an accusation as "just a joke". The core is a claim about amount, degree or importance, not just word choice. Do not check the claim with outside knowledge: the exaggeration or downplaying must be visible in the wording itself.
- **One-sentence definition (for the paper):** Presenting something as far larger, better or worse than warranted, or downplaying it as smaller or less important, including dismissing criticism (adapted from Dimitrov et al., 2021; Piskorski et al., 2023).
- **How to spot it:**
  - Absolute or universal words *that make a claim about the topic*: "কেউই কিছু করেনি" *(no one has done anything)*, "এই দেশ আর কোনোদিনই বদলাবে না" *(this country will never change)*, "ইতিহাসে সবচেয়ে …". On their own these words are weak cues: in real comments only 2 of 10 sampled hits for সবাই / কখনোই / কেউই were EM.
  - Superlative or exclusive claims: "সবচেয়ে সেরা" *(the very best)*, "এসব কাজ একমাত্র ওদের দেশেই সম্ভব" *(such things are only possible in their country)*.
  - Implausibly large numbers or comparisons: "কোটি কোটি মানুষ রাস্তায়" *(crores of people on the streets)*, "হাজারো ছেলে মারা যাচ্ছে" *(thousands of boys are dying)*.
  - Downplaying: "শুধু" *(only)*, "সামান্য" *(minor)*, "এ আর এমন কী" *(it's nothing)*, "মজা করে বলেছি" *(I said it as a joke)*, "এ নিয়ে খবর করার কী আছে" *(what's there to report)*.
  - Euphemisms that make harm sound harmless ("একটু আধটু মোহাব্বত" *a little affection*, said of harassment).
  - Brushing off an opponent's accusation: "এসব অভিযোগের কোনো মানে নেই" *(these accusations mean nothing)*.
- **Includes:** both directions (blowing up and playing down); positive exaggeration ("দেশের সবচেয়ে সফল প্রকল্প" *the most successful project in the country*); superlative praise of a person or product (+ `NC` if it is a label). Include the thing being exaggerated in the span.
- **Excludes (not this):**
  - Emotional words with no claim about degree → `LL`.
  - Neutral statistics or comparisons ("20% higher") → `NONE`.
  - Ordinary uses of সবাই *(everyone)* in requests or greetings ("সবাই দোয়া করবেন" *everyone please pray*) → no label.
  - "Everyone wants / knows it, so …" used as the reason → `OTHER: Bandwagon`.
  - Avoiding an accusation by changing the subject → `OTHER: Presenting Irrelevant Data (Red Herring)` or `OTHER: Whataboutism`.
- **Often co-occurs with:** LL, NC, SM, FP → Section 4.3 (EM/LL).
- **Invented illustration:**
  - ✔ positive: "**এমন ধ্বংসযজ্ঞ এই দেশের ইতিহাসে আর কখনো হয়নি!**" *(Destruction like this has never happened in this country's history!)* → span: the whole sentence. *(invented)*
  - ✔ positive (minimisation): "ও তো শুধু **একটু মজা করেছে**, এ নিয়ে এত হইচই কেন?" *(He only had a bit of fun, why all this fuss?)* → span: "শুধু একটু মজা করেছে". (invented)
  - ✘ negative: "গত বছরের তুলনায় এবার ধানের উৎপাদন ২০% বেশি হয়েছে।" *(Rice production is 20% higher than last year.)* → `NONE`. *(invented)*

### FW (Flag-Waving)

- **ID:** FW
- **SemEval parent:** Pathos, Logos
- **Evidence type:** text / image
- **Definition:** Getting the audience to support (or oppose) an idea or action by appealing to pride in, love for, or the interests of their own group: nation, ethnicity, language, religion, party and so on. The technique uses "our" identity as the reason: "if you are a true patriot, you will do this". National or group symbols (flag, map, Shaheed Minar) in an image can also be FW when they are used to back a message. The idea or action being justified must be in the post; pride words or praise of the group alone are not FW (follows Piskorski et al., 2023).
- **One-sentence definition (for the paper):** Justifying or promoting an idea or action by appealing to pride in, love for, or the interests of the audience's own group, most often the nation (adapted from Dimitrov et al., 2021; Piskorski et al., 2023).
- **How to spot it:**
  - "সত্যিকারের বাঙালি / দেশপ্রেমিক / মুসলমান / … হলে …" *(if you are a true Bengali / patriot / Muslim / …)*.
  - "একজন মুসলমান / বাঙালি হিসেবে আমাদের … উচিত" *(as Muslims / Bengalis, we should …)*. In real comments, this religious-identity form was more common than the national "true patriot" form.
  - Using pride in 1971 or the Liberation War as the reason for a present-day demand.
  - "আমাদের ভাষা / মাটি / ধর্ম রক্ষায় …" *(to protect our language / soil / religion …)*.
  - A flag or map image combined with a call to act or a demand.
- **Includes:** party pride (a party is a group too); pride in religious identity; Banglish ("deshpremik hole …", "muslim hisebe amader …").
- **Excludes (not this):**
  - Raising fear of, or prejudice against, another group → `FP`.
  - A national-day greeting with no message → `NONE`.
  - A symbol attached to a person or party to pass its qualities onto them → `TE`.
  - Only flattering emotional words, no appeal to group identity → `LL`.
  - A praise label for a person ("সত্যিকারের দেশপ্রেমিক ছিলেন উনি" *he was a true patriot*) → `NC` (positive), not FW: no action is justified. In real comments, none of 10 sampled uses of দেশপ্রেমিক / সত্যিকারের / খাঁটি was FW.
  - The writer's own identity as a credential ("আমি মুসলিম হয়ে বলছি …" *as a Muslim, I say …*) → not FW, unless the post asks the audience to act because of their shared identity.
  - "চেতনা" used sarcastically → `NC`, `LL` or `OTHER: Whataboutism`, not FW. In real comments, 8 of 10 sampled uses were sarcastic.
  - A chant such as "… জিন্দাবাদ" with no argued reason → `OTHER: Slogans`.
- **Often co-occurs with:** FP, TE, LL, NC → Section 4.2 (FP/FW), Section 4.5 (TE/FW), Section 4.7 (NC/FW). Watch it against the merge rule (Section 8).
- **Invented illustration:**
  - ✔ positive: "**সত্যিকারের দেশপ্রেমিক বাঙালি হলে** এই পণ্য বর্জন করুন!" *(If you are a true patriotic Bengali, boycott this product!)* → span: "সত্যিকারের দেশপ্রেমিক বাঙালি হলে … বর্জন করুন". *(invented)*
  - ✔ positive (religious identity): "**একজন মুসলমান হিসেবে আমাদের** সবার অমুক কোম্পানির পণ্য **বর্জন করা উচিত**।" *(As Muslims, we should all boycott company X's products.)* → span: "একজন মুসলমান হিসেবে আমাদের … বর্জন করা উচিত". *(invented)*
  - ✘ negative: "সবাইকে মহান বিজয় দিবসের শুভেচ্ছা।" *(Greetings to all on Victory Day.)* → `NONE`: a greeting, no demand. *(invented)*

### DO (Doubt)

- **ID:** DO
- **SemEval parent:** Ethos
- **Evidence type:** text
- **Definition:** Raising questions or suspicion about the credibility or competence of a person, organisation or piece of information, so that the audience stops trusting it, without making a direct moral accusation. It often comes as a question ("আদৌ কি …?" *is it really …?*) or an insinuation, sometimes by recalling past failures. Instead of arguing about the issue, the post makes the speaker or the source look untrustworthy.
- **One-sentence definition (for the paper):** Questioning the credibility, competence or trustworthiness of a person, organisation or piece of information instead of engaging with the issue (adapted from Dimitrov et al., 2021; Piskorski et al., 2023).
- **How to spot it:**
  - Rhetorical questions: "সত্যিই কি …?" *(is it really …?)*, "কতটা বিশ্বাস করা যায়?" *(how far can we believe this?)*.
  - Questioning qualifications or the right to judge: "আপনারা কয়জন পরীক্ষা দিয়ে বিচারক হয়েছেন?" *(how many of you passed any exam to become judges?)*.
  - Doubting the source or the process: "কে জানে এই জরিপের টাকা কারা দিয়েছে" *(who knows who paid for this survey)*, "যার বিরুদ্ধে অভিযোগ, তদন্তও করছে সে-ই" *(the accused is running the inquiry)*.
  - Discrediting a news item or outlet: "সব মিথ্যা খবর" *(it is all false news)*, "হলুদ সাংবাদিকতা" *(yellow journalism)*. Saying that a *person or group* lies ("ওরা মিথ্যা ছড়াচ্ছে" *they are spreading lies*) → `SM` (Section 4.4).
  - Rumour framing that hints at incompetence ("শুনছি ভেতরে নাকি অবহেলা ছিল" *I hear there was negligence inside*).
  - Recalling past failure: "আগেও তো কথা রাখেননি" *(he didn't keep his word before either)*.
  - "তথাকথিত" *(so-called)* before *information or expertise used as evidence* ("তথাকথিত বিশেষজ্ঞ মতামত" *so-called expert opinion*). Before a person or group it is usually `NC` (Section 4.1).
- **Includes:** doubt about institutions, surveys or news outlets; questioning a person's competence; sarcastic doubt (see Section 2.9).
- **Excludes (not this):**
  - A moral accusation stated as fact → `SM`.
  - A genuine question asking for information ("When is the form deadline?"; "এটা কি আসল ছবি?" *is this the real photo?*) → `NONE`.
  - Deflecting criticism with "you did it too" or "where were you then?" → `OTHER: Whataboutism` (Section 4.8).
- **Often co-occurs with:** NC, SM → Section 4.4 (DO/SM), Section 4.8 (DO/Whataboutism).
- **Invented illustration:**
  - ✔ positive: "যিনি নিজেই তিনবার কথা বদলেছেন, **তাঁর এই প্রতিশ্রুতি কতটা বিশ্বাস করা যায়?**" *(He has changed his story three times himself; how far can we trust this promise?)* → span: the whole sentence. *(invented)*
  - ✘ negative: "প্রতিবেদনের তথ্যের উৎস জানতে চেয়ে মন্ত্রণালয়ে চিঠি দিয়েছে সংসদীয় কমিটি।" *(A parliamentary committee has written to the ministry asking for the report's sources.)* → `NONE`: neutral report. *(invented)*

### TE (Transfer / Strong Emotions; merged, image-driven)

- **ID:** TE
- **SemEval parent:** Ethos, Pathos
- **Evidence type:** image (+ text)
- **Definition:** Using an image to attach a symbol or scene to a person, party or idea so that the symbol's good or bad qualities pass onto that target (Transfer), or using an image with strong emotional force to influence the audience (Appeal to Strong Emotions). This is mainly an image-driven technique: never give **TE from text alone**; at least one image box is required. SemEval reserves both techniques for images, and both work through visual association or emotion; kept separate, each would have very few examples and would be hard to tell apart, so CampNet merges them.
- **One-sentence definition (for the paper):** Using images to transfer the positive or negative qualities of a symbol or scene onto a target, or to provoke strong emotions; merges SemEval's Transfer and Appeal to (Strong) Emotions, both of which SemEval reserves for images (adapted from Dimitrov et al., 2021, 2024).
- **Record the sub-type:** for each `TE` evidence mark, identify `transfer` (a symbol or scene passes its positive or negative qualities to a target), `strong emotion` (the image itself evokes strong feeling), or both. This keeps the merge reversible: the pilot can then report α and counts for each half separately. In SemEval-2024's English data (subtask 2a), Transfer appeared in 2,286 memes and Appeal to (Strong) Emotions in 537, so Transfer alone may pass the five-positive rule.
- **How to spot it:**
  - A symbol placed next to or over someone's picture (flag, religious symbol, blood, chains, hate symbols).
  - Emotion created with colour or filters (a blood-red tint, black-and-white mourning images).
  - A crying child, injured people or a scene of grief, attached to a message.
  - Glorifying someone by placing them next to a revered symbol (Shaheed Minar, the National Memorial).
- **Includes:** association in both directions (positive and negative); edited meme images; a message carried by the image alone, with no caption. Tick `cross-modal` on this label only when the technique cannot be seen from the text alone or the image alone (Section 2.1).
- **Excludes (not this):**
  - Emotion or fear in the text only → `LL` or `FP`.
  - A symbol used to rally the audience's own group, with no qualities passed onto a target → `FW`.
  - An ordinary, unedited news photo with a neutral caption → `NONE`.
  - An image showing someone as a criminal (an accusation about character) → `SM` (TE may also apply).
- **Often co-occurs with:** FW, FP, SM → Section 4.5 (TE/FW).
- **Invented illustration:**
  - ✔ positive: Image: a bloody handprint placed over Leader X's photo, red filter; caption "মনে রাখবেন।" *(Remember.)* → box: the handprint and the leader's face. *(invented)*
  - ✘ negative: Image: an ordinary news photo of people laying flowers at the Shaheed Minar; caption "আজ সকালে শ্রদ্ধা নিবেদন করা হয়।" *(Tributes were paid this morning.)* → `NONE`. *(invented)*

### OTHER (Other technique)

- **ID:** OTHER
- **SemEval parent:** the named technique's parent (looked up from Dimitrov et al., 2024, Fig. 3, in the export script; annotators do not choose it)
- **Evidence type:** any
- **Definition:** The post uses a persuasion technique, but none of the eight techniques above fits. Then label `OTHER` and **always** write the name of the SemEval technique from the list below. `OTHER` without a name is not accepted: the coarse level (Ethos / Pathos / Logos) is derived from the name, and among the eight CampNet techniques only FP and FW reach Logos. Pick the name from a fixed drop-down; do not type free text.
- **One-sentence definition (for the paper):** A persuasion technique from the SemEval-2024 inventory that is not one of the eight CampNet techniques; the annotator must name it.
- **How to spot it:**
  - The post clearly pushes towards an opinion or action, but none of the eight definitions applies.
  - A recognisable argument pattern: a counter-accusation, a slogan, "everyone is doing it", appeal to an authority, only two options.
  - One of the names in the list below fits.
- **Includes:** These 13 SemEval techniques. The **label value** is the exact SemEval-2021 label string (in code font), which the export script maps to the SemEval-2024 hierarchy.
  - `Whataboutism`: answering criticism with a counter-accusation or with "where were you then?" instead of a reply ("তখন কোথায় ছিলেন?" *where were you then?*). Also covers "you did the same on this very issue". "কোথায় ছিলেন / কই ছিলি" is Whataboutism when it deflects a criticism. "এতদিন কোথায় ছিলেন?" said as a welcome is not.
  - `Slogans`: a short, catchy, emotional phrase. Fixed chant formulas count when they stand as a chant: "… জিন্দাবাদ" *(long live …)*, "… নিপাত যাক" *(down with …)*, "… মুর্দাবাদ", "… এর ফাঁসি চাই" *(we want … hanged)* (Section 4.9).
  - `Bandwagon`: "everyone is doing / wants / knows it, so you should too" ("সবাই তো এটাই চায়" *everyone wants this*).
  - `Appeal to authority`: true because an authority or famous person said so.
  - `Glittering generalities (Virtue)`: vague value words (ন্যায় *justice*, স্বাধীনতা *freedom*, উন্নয়ন *development*) used to make someone or something look good.
  - `Repetition`: repeating the same message across the post; mark every repeat, including the first (follows Piskorski et al., 2023). One word repeated in a single burst for emphasis ("স্যালুট স্যালুট স্যালুট") is `LL`, not Repetition.
  - `Misrepresentation of Someone's Position (Straw Man):` distorting the opponent's position and refuting the distorted version.
  - `Presenting Irrelevant Data (Red Herring)`: bringing in an irrelevant topic to pull attention away.
  - `Causal Oversimplification`: blaming one cause or one person for a complex problem ("ঘুষখোরদের কারণেই আজ দেশের এই অবস্থা" *the country is in this state only because of bribe-takers*). The most frequent OTHER name in real comments.
  - `Black-and-white Fallacy/Dictatorship`: presenting only two options ("হয় আমাদের সাথে, নয় শত্রু" *either with us or an enemy*). A prayer formula ("আল্লাহ, হয় হেদায়েত দাও নয়তো শাস্তি দাও" *God, either guide them or punish them*) is not this (Section 2.11).
  - `Thought-terminating cliché`: a stock phrase or proverb that ends discussion ("যা হওয়ার তা-ই হবে" *what will be, will be*; "যেই লাউ সেই কদু" *same gourd, different name*).
  - `Reductio ad hitlerum`: getting the audience to reject someone by *comparing* them to, or linking them with, a hated group or person. A hated name used as a plain label is `NC` (see the রাজাকার rule under NC).
  - `Obfuscation, Intentional vagueness, Confusion`: deliberately unclear wording that lets readers read their own meaning into it.
- **Parents of the 13 names** (Dimitrov et al., 2024, Fig. 3; for reporting only)

| OTHER name | Parent |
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

- **Expect few positives:** In SemEval-2021's meme training data, Bandwagon and Red Herring had 1 example each, and Repetition and Obfuscation had 3 each.
- **Excludes (not this):**
  - One of the eight techniques fits → that ID, not `OTHER`.
  - No persuasion at all → `NONE`.
  - You cannot name any technique → see Section 4.6.
  - A threat, call to violence or plain insult → not `OTHER` (Section 2.10).
- **Often co-occurs with:** LL, SM, FW, NC → Section 4.6 (OTHER/NONE), Section 4.8, Section 4.9.
- **Invented illustration:**
  - ✔ positive: "**ওরাও তো ক্ষমতায় থাকতে একই কাজ করেছিল, তখন কোথায় ছিলেন?**" *(They did the same thing when they were in power; where were you then?)* → `OTHER: Whataboutism`, span: the whole sentence. *(invented)*
  - ✘ negative: "আজ আবহাওয়া খুব সুন্দর, বিকেলে পার্কে হাঁটতে গেলাম।" *(Lovely weather today, I went for a walk in the park.)* → `NONE`. *(invented)*

### NONE (No technique)

- **ID:** NONE
- **SemEval parent:** None
- **Evidence type:** (no evidence needed)
- **Definition:** The post uses no propaganda technique. This covers news reporting, neutral information or announcements, neutral humour, personal or everyday posts, greetings and advertisements. `NONE` can **never be combined** with another label: if you find even one technique, drop `NONE`.
- **One-sentence definition (for the paper):** The post uses no persuasion technique (e.g. news reporting, neutral information, neutral humour, personal posts, greetings, ads); NONE cannot be combined with any other label.
- **How to spot it:**
  - News with a source: "… বলেছেন" *(… said)*, "… জানিয়েছে" *(… reported)*, a date and place.
  - Information or announcements: schedules, notices, results.
  - Greetings, prayers, personal life updates.
  - Thanks or praise addressed to the page or creator ("অসাধারণ ভিডিও ভাই" *great video, brother*) and genuine questions.
  - Test: is the post using a technique to change the reader's opinion or behaviour? If not, NONE.
- **Includes:** neutral news on sensitive topics; news that neutrally quotes someone else's propaganda (Section 2.8); neutral humour that attacks no one; posts whose only content is a threat or insult with no technique (Section 2.10); fixed phrases (Section 2.11).
- **Excludes (not this):**
  - Any technique found → that ID (drop `NONE`).
  - Persuasive, but none of the eight fits → `OTHER` + name.
- **Often co-occurs with:** none (cannot co-occur with any label) → Section 4.6 (OTHER/NONE).
- **Invented illustration:**
  - ✔ positive: "আগামীকাল সকাল ১০টায় কলেজের পুনর্মিলনী, সব প্রাক্তন শিক্ষার্থী আমন্ত্রিত।" *(College reunion tomorrow at 10 a.m.; all former students are invited.)* → `NONE`. *(invented)*
  - ✘ negative: "এই সরকার জনগণের শত্রু!" *(This government is the enemy of the people!)* → not `NONE`; `NC` ("জনগণের শত্রু"). *(invented)*

### Coarse level (for reporting; annotators never choose it)

A post is Ethos / Pathos / Logos if any of its labels maps there, using the "SemEval parent" field above (for `OTHER`, the parent of the named technique). Scripts derive it.
