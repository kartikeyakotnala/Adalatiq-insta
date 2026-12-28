# Fact-check: Episode 6, 128-emergency-treatment "Pehle paise, phir ilaaj?"

Checked on 2026-12-28. I checked every `lines[].text` (bracketed delivery tags ignored), every on-screen text in `beats` (caption, bignum, rule line1/line2, endcard), `cover`, and `reel_caption.txt`. The only basis for claims is `queue/2026-12-31-1830-128-emergency-treatment-en/post.json`. That post was verified in `reports/week-2026-12-28.md` (section "emergency-treatment/factcheck.md (pass 1)" and the re-check "emergency-treatment: PASS"). Those reports quote MV Act s.134(a), s.134A, s.162; PIB 29.01.2026 (PRID 2220125); Good Samaritan Rules PIB (PRID 1660551); Rah-Veer PIB 04.01.2026 (PRID 2211227); BNSS s.397; BNS s.200; S.O. 952(E).

Government sources I re-opened today:
- PIB 04.01.2026 (https://pib.gov.in/PressReleasePage.aspx?PRID=2211227): "anyone who helps an accident victim receive medical attention within the Golden Hour is **eligible** for a ₹25,000 reward". So the reward depends on conditions and is not automatic for every helper.
- PM RAHAT status: I searched for any notification that ends or replaces the scheme. I found none. The pass-1 report (27.12.2026) also found no change effective 1 Jan 2027. The scheme is treated as in force on 2026-12-28. Latest government reference: PIB 14.02.2026, PM RAHAT launch (https://pib.gov.in/PressReleasePage.aspx?PRID=2228172); gazette S.O. 952(E) (https://egazette.gov.in/WriteReadData/2026/270414.pdf).

## Claims table

| # | Where | Claim | Verdict | Reason | Exact replacement (FIX only) |
|---|---|---|---|---|---|
| 1 | l01; "ROAD ACCIDENT!", "\"PEHLE PAISE JAMA KARO!\"" | Story setup: hospital says pay first | PASS | This is the story's hook, not a legal claim. l03 and l04 answer it. | — |
| 2 | l02; "PEHLE ILAAJ!", "POLICE KA CHAKKAR?" | Rahul's fear | PASS | Rahul's own words, and l05 answers them. The Hindi is natural. | — |
| 3 | l03 "सड़क हादसे में घायल को डॉक्टर तुरंत देखेंगे — कागज़ी कार्रवाई का इंतज़ार किए बिना। ये क़ानून है।" | Duty to treat immediately | **FIX** | "Doctor" is a fair plain word for "every registered doctor / doctor on duty". "कागज़ी कार्रवाई का इंतज़ार किए बिना" matches "without waiting for procedural formalities". The line does not say the hospital can never ask for money, and it does not say treatment is free. That is correct. The problem: "देखेंगे" only means "will look at / attend". The duty in the post is to attend **and give medical aid**. The hook is "pay first, then treatment", so the answer has to say *treatment*. The on-screen rule already says "TURANT ILAAJ". All cue words stay: तुरंत, कागज़ी, क़ानून. | `[firm, clear] सुनो राहुल! सड़क हादसे के घायल का इलाज डॉक्टर को तुरंत करना होगा — कागज़ी कार्रवाई का इंतज़ार किए बिना। ये क़ानून है।` |
| 4 | Beat l03 rule "ACCIDENT? TURANT ILAAJ" / "FORMALITY KA INTEZAAR NAHI"; "YE KAANOON HAI!" | Same | PASS | Matches post slide 1. | — |
| 5 | Hook vs answer (l01 → l03/l04) | Is "pehle paise jama karo" fairly shown as wrong in a road accident? | PASS (with fix #3) | With #3, the reel says treatment must start immediately without waiting for formalities, and that cashless treatment may be available. That fairly answers "pay first" for a road accident. It does not overstate: the reel never says money can never be asked for, or that all treatment is free. The post does not say either. | — |
| 6 | l04 "और इलाज कैशलेस मिल सकता है — हर घायल को डेढ़ लाख रुपये तक, हादसे से सात दिन तक, तय अस्पतालों में।" | Cashless ₹1.5 lakh, per victim, 7 days, designated hospitals | PASS | Matches post slide 2 (PIB 29.01.2026). "मिल सकता है" is a fair hedge: the cover depends on a designated hospital and has the ₹1.5 lakh / 7-day caps. "तय अस्पताल" is plain Hindi for designated hospitals. PM RAHAT is still in force (see above). | — |
| 7 | l04 "आयुष्मान भारत वाले अस्पताल भी इनमें शामिल हैं।" | AB PM-JAY empanelled hospitals are designated | PASS | People commonly use "आयुष्मान भारत वाले अस्पताल" for PM-JAY (Ayushman card) hospitals. The caption names PM-JAY. | — |
| 8 | l04 "कौन सा अस्पताल — एक-एक-दो बताएगा।" | 112 guidance | PASS | Post note: "112 can guide you to one". Optional, for more natural speech: "कौन सा अस्पताल — एक-एक-दो पर फ़ोन करो, वो बताएँगे।" (keeps cue word एक-एक-दो). | — |
| 9 | Beat l04 "CASHLESS ILAAJ", "₹1.5 LAKH", "HAR GHAYAL · 7 DIN TAK", "AYUSHMAN BHARAT HOSPITALS BHI", "KAUNSA HOSPITAL? 112 SE PUCHHO" | Cashless on screen | **FIX** (one caption) | Many people watch reels muted. On screen there is no mention of designated hospitals. "AYUSHMAN BHARAT HOSPITALS BHI" ("Ayushman hospitals too") then reads as "every hospital, and Ayushman ones too". Put the "tay hospitals" limit into that caption. The cue word आयुष्मान stays. The other captions PASS. | Change "AYUSHMAN BHARAT HOSPITALS BHI" → `TAY HOSPITALS MEIN · AYUSHMAN WALE BHI` (cue word unchanged: `आयुष्मान`; shrink size to ~58 if it overflows) |
| 10 | l05 "और मदद करने वाले पर कोई केस नहीं — जब तक लापरवाही न हो।" | No civil/criminal action unless negligent | PASS | Matches post slide 3, item 1, in simple words. Optional: "जब तक उसकी अपनी लापरवाही न हो" makes clear that it means the helper's own negligence, not the hospital's. The cue word लापरवाही stays. | — |
| 11 | l05 "नाम-पता बताने के लिए कोई मजबूर नहीं कर सकता, और गवाह बनना तुम्हारी मर्ज़ी।" | Name/address; witness is voluntary | PASS | Post slide 3, items 2 and 4. The voice leaves out respectful treatment, but the caption has it. That is fine. | — |
| 12 | Beat l05 rule "MADAD KARNE WALA SURAKSHIT" / "LAAPARWAHI NAHI TO CASE NAHI"; "NAAM-PATA ZAROORI NAHI"; "GAWAH BANNA: TUMHARI MARZI" | Same | PASS | Fair plain summaries. | — |
| 13 | l06 "ऊपर से — राह-वीर योजना में पच्चीस हज़ार रुपये का इनाम भी!" | Rah-Veer ₹25,000 | **FIX** | This line comes right after "मदद करने वाला" and right before "मदद करो, डरो मत!". So it sounds as if every helper (Rahul) gets ₹25,000 automatically. The post only says "Reward: ₹25,000 under Rah-Veer". PIB 04.01.2026 says a helper is "**eligible**", and only on conditions (getting the victim medical help within the Golden Hour). Use the same hedge as l04. Do not add the conditions, because they are not in the post. Cue words stay: राह-वीर, पच्चीस, इनाम. | `[punchy, happy] ऊपर से — राह-वीर योजना में पच्चीस हज़ार रुपये का इनाम भी मिल सकता है!` |
| 14 | Beat l06 "RAH-VEER INAAM", "₹25,000" | Same | PASS | Labels only. With the voice fix they are not misleading. | — |
| 15 | l07 "मतलब — मदद करो, डरो मत!"; "MADAD KARO, DARO MAT!" | Takeaway | PASS | Fair summary of the Good Samaritan protections. | — |
| 16 | l08 "AdalatIQ डॉट कॉम। फ्री, किसी भी भाषा में।"; l09; endcard "Agla episode jald!", "FOLLOW KARO!", "Ye reel har ghar tak bhejo" | Brand CTA | PASS (not a legal claim) | Series boilerplate. "Any language" is a product claim, not a legal one. The owner must confirm it. | — |
| 17 | Cover "ROAD ACCIDENT" / "PEHLE PAISE, / PHIR ILAAJ?"; series ep 6 | Labels | PASS | A question, not a claim. Ep 6 matches the caption. | — |
| 18 | Caption hook "Accident ke baad hospital bole \"pehle paise jama karo\"? 😰 Aur madad karne wale ko police ka darr?" | Hook | PASS | A question. | — |
| 19 | Caption ✅1 "Road accident mein ghayal ko doctor turant dekhenge, kaagzi kaarvaai ka intezaar kiye bina" | Duty to treat | **FIX** | Same problem as #3. | `✅ Road accident mein ghayal ka ilaaj doctor ko turant karna hoga, kaagzi kaarvaai ka intezaar kiye bina` |
| 20 | Caption ✅2 "Cashless ilaaj: har ghayal ko ₹1.5 lakh tak, accident se 7 din tak, tay hospitals mein (Ayushman Bharat PM-JAY wale hospitals bhi). Kaunsa hospital? 112 guide karega" | Cashless | PASS | Matches post slide 2 and the note. It includes "tay hospitals". | — |
| 21 | Caption ✅3 "Madad karne wale (Good Samaritan) par koi civil ya criminal case nahi, jab tak laaparwahi na ho" | GS immunity | PASS | Post slide 3, item 1. | — |
| 22 | Caption ✅4 "Naam-pata batane ke liye koi majboor nahi kar sakta; izzat se bartaav hoga; gawah banna aapki marzi" | GS protections | PASS | Post slide 3, items 2–4. | — |
| 23 | Caption ✅5 "Rah-Veer yojana mein ₹25,000 ka inaam" | Rah-Veer | **FIX** | Same problem as #13: it reads as automatic. | `✅ Rah-Veer yojana mein ₹25,000 ka inaam bhi mil sakta hai` |
| 24 | Caption "Ye bhi jaano: rape, acid attack aur kuch POCSO apradhon ke peediton ko har hospital, sarkari ho ya private, turant muft ilaaj dega." | BNSS s.397 | PASS | Post slide 4 says "every hospital, public or private", "immediately", "free first-aid or medical treatment", and "certain POCSO offences". The caption leaves out "related sexual offences" and "inform police", which is fine for a side note. Optional, closer to the post: "…turant muft first-aid ya ilaaj dena hoga." | — |
| 25 | Caption "Mana karna apradh hai." | BNS s.200 | **FIX** | The post's slide title does say "Refusing is a crime". But the body says something narrower: the **person in charge of the hospital** who breaks this duty **can be punished**, with jail up to 1 year, or a fine, or both. Without that, "Mana karna apradh hai" is vague about who is punished. Placed after the road-accident points, it can also be read as applying to road accidents, which the post does not say. Say it simply and tie it to this duty. | `Mana karne par hospital ke incharge ko 1 saal tak ki jail, ya jurmana, ya dono ho sakte hain.` |
| 26 | Caption "Har ghar tak pahunchao, kisi ki jaan bach sakti hai 🙏" | CTA | PASS | Not a legal claim. | — |
| 27 | Caption source line "Motor Vehicles Act 1988 (Sec 134, 134A, 162) · Good Samaritan Rules 2020 · PM RAHAT Scheme · BNSS 2023 (Sec 397) · BNS 2023 (Sec 200) · PIB" | Sources | PASS | Matches the post's sources. The Clinical Establishments Act is left out, which is correct because the reel does not use it. | — |
| 28 | Caption disclaimer, follow line, CTA, hashtags | Boilerplate | PASS (note) | Not legal claims. #UPSC #Constitution #Exam #Job are off-topic. The same note was made on the post. | — |

## Hindi / voice notes
- The voice is natural spoken Hindi with no section numbers. Keep it that way.
- l03 fix: "घायल का इलाज डॉक्टर को तुरंत करना होगा" reads naturally and avoids "घायल को डॉक्टर को", which has two को.
- l04 "एक-एक-दो बताएगा" is acceptable. The optional "एक-एक-दो पर फ़ोन करो, वो बताएँगे" is more natural (see #8).
- l05 switches from "मदद करने वाले" to "तुम्हारी मर्ज़ी". That is fine, because the narrator is speaking to Rahul.
- Series boilerplate "फ्री": the standard spelling is "फ़्री". Change it everywhere or nowhere.

## Required fixes (summary)
1. **l03:** `[firm, clear] सुनो राहुल! सड़क हादसे के घायल का इलाज डॉक्टर को तुरंत करना होगा — कागज़ी कार्रवाई का इंतज़ार किए बिना। ये क़ानून है।` (cue words तुरंत, कागज़ी, क़ानून unchanged)
2. **Beat l04 caption:** "AYUSHMAN BHARAT HOSPITALS BHI" → `TAY HOSPITALS MEIN · AYUSHMAN WALE BHI` (cue `आयुष्मान` unchanged)
3. **l06:** `[punchy, happy] ऊपर से — राह-वीर योजना में पच्चीस हज़ार रुपये का इनाम भी मिल सकता है!` (cue words unchanged)
4. **Caption ✅1:** `✅ Road accident mein ghayal ka ilaaj doctor ko turant karna hoga, kaagzi kaarvaai ka intezaar kiye bina`
5. **Caption ✅5:** `✅ Rah-Veer yojana mein ₹25,000 ka inaam bhi mil sakta hai`
6. **Caption "Mana karna apradh hai."** → `Mana karne par hospital ke incharge ko 1 saal tak ki jail, ya jurmana, ya dono ho sakte hain.`

OVERALL: FAIL

## Resolution (drafter, 2026-12-28)
All required fixes applied verbatim; on-screen Rah-Veer title also hedged (INAAM MIL SAKTA HAI). Script marked verified.
