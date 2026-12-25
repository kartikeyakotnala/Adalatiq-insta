# Fact-check: Episode 070 "Koi peechha karta hai?"

Checked on 2026-12-25 by an independent reviewer who did not draft the script. I checked every `lines[].text` (ignoring the [tags]), every on-screen text in `beats` (caption, rule line1/line2, bignum, browser url/sub, icon label, phone screen, endcard ask), the `cover`, and `reel_caption.txt`. The only basis used was `queue/2026-12-06-1830-070-stalking-en/post.json` and the official quotes in `reports/week-2026-11-30.md` (070-stalking factcheck.md and factcheck2.md). The quotes there come from: the BNS Sec 78 (WB Home Dept copy), BNSS Sec 173(1) and its proviso plus the First Schedule (NCRB), PIB WCD PRID 2085609 (18 Dec 2024), and PIB WCD PRID 2239605 (13 Mar 2026). Those quotes were enough, so I opened no new web pages.

Key source wording:
- **Sec 78(1)(i):** "Any man who— (i) follows a woman and contacts, or attempts to contact such woman to foster personal interaction repeatedly despite a clear indication of disinterest by such woman".
- **Sec 78(2):** "on first conviction … may extend to three years … fine"; "on a second or subsequent conviction … may extend to five years … fine".
- **First Schedule:** "Cognizable. Bailable" (first conviction); "Cognizable. Non-bailable" (second or later).
- **BNSS 173(1), first proviso:** the information is recorded by a woman officer "if the information is given by the woman against whom an offence under … section 78 … is alleged".

| # | Item | Claim / text | Verdict | Reason | Exact replacement (FIX only) |
|---|---|---|---|---|---|
| 1 | l01 + captions "ROZ SHAAM...", "KOI PEECHHA KAR RAHA HAI?" | Story setup: Priya feels someone follows her on her way back from college | PASS | Story only, no legal claim. The Hindi is natural. | — |
| 2 | l02 + caption "MANA KIYA... PHIR BHI!" | "I clearly said no, and still messages come every day" | PASS | Matches the elements of 78(1)(i): following, repeated contact, clear disinterest. | — |
| 3 | l02 phone screen ("Hi", "Reply kyon nahi karti?", [me] "Please message mat karo", "Kal bhi dekha tha tumhe", "Online kyon ho?", "Jawab do") | Example stalker messages | PASS | Not misleading. Her refusal comes before the messages continue, so this correctly shows contact "despite a clear indication of disinterest". "Kal bhi dekha tha" hints at following and "Online kyon ho?" hints at monitoring. Nothing graphic or sexualised. | — |
| 4 | l03 + "BAS PARESHAN KARNA?", "STALKING", "YE APRADH HAI!", "AAIYE SAMJHATA HOON" | "Not just harassment, it's stalking and it's a crime" | PASS | Post S1: "Yes, stalking is a crime" (Sec 78). "ये" refers to the pattern in l02, not a single act. "समझाता हूँ" is correct for the narrator: voices.json sets narrator gender = male. | — |
| 5 | l04 (voice) | "किसी महिला का पीछा करना, और उसके साफ़ मना करने के बाद भी बार-बार संपर्क करना… — ये स्टॉकिंग है।" | FIX | Two problems. (a) **Who the law covers:** Sec 78 says "Any man who… follows a woman" and post S1 says "A man stalks a woman". The line drops the offender's gender, so it sounds as if anyone can commit this offence. (b) **Understatement:** the law needs a "clear indication of disinterest", not only a spoken "no". "साफ़ मना करने" can make a listener think it doesn't count unless she said no out loud, but disinterest can also be shown by blocking or ignoring. The word anchors "पीछा", "साफ़ मना" and "स्टॉकिंग" are kept. | `[clear, confident] पहली बात — अगर कोई आदमी किसी महिला का पीछा करे, और वो साफ़ मना कर दे या साफ़ बेरुख़ी दिखा दे, फिर भी वो आदमी बार-बार संपर्क करे, या करने की कोशिश करे — तो ये स्टॉकिंग है।` |
| 6 | l04 rule "PEECHHA + BAAR-BAAR CONTACT / = STALKING"; caption "BNS 2023 · Sec 78" | Shorthand definition and citation | PASS | Correct shorthand for 78(1)(i). The citation is correct. | — |
| 7 | l04 caption "MANA KARNE KE BAAD BHI" | On-screen disinterest condition | FIX | Same understatement as #5(b). | `SAAF MANA YA BERUKHI KE BAAD BHI` |
| 8 | l05 + "ONLINE STALKING BHI!", browser "internet · e-mail" / "Monitor karna = stalking" | Monitoring her internet, e-mail or any electronic communication is also stalking | PASS | Sec 78(1)(ii) and post S2. "ये भी स्टॉकिंग है" correctly presents this as a separate limb. The Hinglish "मॉनिटर करना" is natural for the audience. | — |
| 9 | l06 (voice) | "पहली बार दोषी होने पर तीन साल तक की जेल और जुर्माना। दोबारा दोषी होने पर, पाँच साल तक।" | PASS | Matches Sec 78(2) and post S4. It correctly says "दोषी होने पर" (conviction), and "तक" (maximum). Optional: end with "पाँच साल तक की जेल और जुर्माना" to match the post's "plus fine". | — |
| 10 | l06 rule line1 "SAZA: PEHLI BAAR" | On-screen punishment heading | FIX | "Pehli baar" on its own reads as "first time / first offence", but the law and the voice line say *first conviction*. | `SAZA: PEHLI BAAR DOSHI` |
| 11 | l06 rule line2 "3 SAAL TAK JAIL + JURMANA"; bignums "3 SAAL", "5 SAAL"; caption "DOBARA DOSHI: 5 SAAL TAK" | Punishment figures | PASS | Correct. A bare bignum could look like a fixed term, but "TAK" appears on screen at the same moment, so it is acceptable. | — |
| 12 | l07 + rule "COGNIZABLE OFFENCE / BINA WARRANT ACTION", icon "POLICE" | "ये संज्ञेय अपराध है। पुलिस बिना वारंट कार्रवाई कर सकती है।" | PASS | First Schedule: "Cognizable". BNSS 2(1)(g) allows arrest without warrant, and post S5 says "Police can act without a warrant". "कार्रवाई" matches the post and does not overstate it as automatic arrest. The script does not mention bailability. That omission is acceptable because nothing implies the offence is non-bailable. Optional add: "पहली बार ज़मानती है, दोबारा पर ग़ैर-ज़मानती।" | — |
| 13 | l08 (voice) | "एफ़आईआर किसी भी थाने में करा सकती हैं — और आपकी शिकायत एक महिला अधिकारी दर्ज करेंगी।" | PASS | BNSS 173(1): "irrespective of the area", and the first proviso. The feminine "करा सकती हैं" and "आपकी" address the woman victim, which is exactly when the proviso applies. Optional precision: "…किसी भी थाने में, चाहे घटना कहीं भी हुई हो…". | — |
| 14 | l08 captions "KISI BHI THANE MEIN FIR", "MAHILA ADHIKARI DARJ KAREGI" | On-screen FIR and woman-officer points | PASS | The voice line "आपकी शिकायत" gives the context. Minor: "KARENGI" would match the respectful voice line, but this is not required. | — |
| 15 | l09 (voice) | "इमरजेंसी में — एक-एक-दो। ऑनलाइन स्टॉकिंग? साइबरक्राइम डॉट जीओवी डॉट इन, या कॉल करें — उन्नीस सौ तीस।" | PASS | PIB 2239605 (ERSS-112), PIB 2085609 (cybercrime.gov.in, helpline 1930), post S7. Optional: say 1930 digit by digit ("एक-नौ-तीन-शून्य") to match how 112 is read, but the current reading is not wrong. | — |
| 16 | l09 "EMERGENCY", bignum "112", "ONLINE STALKING?", browser url "cybercrime.gov.in", "CYBER HELPLINE: 1930" | Helpline numbers and portal URL on screen | PASS | Correct per the PIB sources. | — |
| 17 | l09 browser sub "National Cyber Crime Portal" | Portal name | FIX | The official name in the post's Source 3 and PIB 2085609 is "National Cyber Crime Reporting Portal". | `National Cyber Crime Reporting Portal` |
| 18 | l10 + "AB DARR NAHI!", "REPORT KARUNGI!" | Priya decides to report | PASS | Empowering. It does not blame victims who are afraid. | — |
| 19 | l11 + "DIDI, MAIN SAATH HOON" | Rahul offers support | PASS | Supportive, and he doesn't take over: Priya still makes the report, which fits the proviso. Mixing "आपके" with "चलो" is natural between siblings. | — |
| 20 | l12 | "AdalatIQ डॉट कॉम। फ्री, किसी भी भाषा में।" | PASS | Brand line, not a legal claim. "Free" is supported by the post caption. The 075 report shows the owner confirmed "किसी भी भाषा में" as their own product description. | — |
| 21 | l13 + endcard ask "Jise zaroorat hai, use bhejo" | Share request | PASS | Sensitive and appropriate. | — |
| 22 | Cover tag "WOMEN SAFETY", "KOI PEECHHA / KARTA HAI?", "EP 4" | Cover text | PASS | A hook question, not a claim. Please confirm "EP 4" is the intended number (075 is EP 3). | — |
| 23 | Caption hook | "Raat ko ghar lautte waqt kisi ne kabhi peechha kiya hai? 😟 Ye "bas pareshan karna" nahi, ye crime hai." | FIX | **Overstates.** Being followed once ("kabhi") is not stalking by itself. 78(1)(i) needs following *and* repeated contact despite clear disinterest. "Raat ko" also contradicts the script's "रोज़ शाम". | `Koi roz peechha karta hai, mana karne par bhi baar-baar contact karta hai? 😟 Ye "bas pareshan karna" nahi, ye stalking hai, aur crime hai.` |
| 24 | Caption share line, "Reel poori dekho 🙏" | Engagement lines | PASS | Fine. (Style note: 🙏 appears twice in a row.) | — |
| 25 | Caption ✅1 | "Kisi mahila ka peechha karna aur uske saaf mana karne ke baad bhi baar-baar contact karna = stalking" | FIX | Same as #5: the offender is "a man" and the law requires a "clear indication of disinterest". | `✅ Koi aadmi kisi mahila ka peechha kare aur uske saaf mana karne ya berukhi dikhane ke baad bhi baar-baar contact kare (ya koshish kare) = stalking` |
| 26 | Caption ✅2 | "Uska internet, e-mail ya electronic communication monitor karna bhi stalking hai" | PASS | Sec 78(1)(ii). | — |
| 27 | Caption ✅3 | "Saza: pehli baar 3 saal tak jail + jurmana; dobara doshi hone par 5 saal tak" | FIX | "pehli baar" should say first *conviction*, as #10 does. This also makes it parallel with "dobara doshi". | `✅ Saza: pehli baar doshi hone par 3 saal tak jail + jurmana; dobara doshi hone par 5 saal tak jail + jurmana` |
| 28 | Caption ✅4 | "Cognizable offence: police bina warrant action le sakti hai" | PASS | First Schedule and post S5. | — |
| 29 | Caption ✅5 | "FIR kisi bhi thane mein; shikayat mahila adhikari darj karegi" | FIX | **Who records the complaint:** the 173(1) proviso applies when *the woman herself* gives the information. As written, the caption implies a woman officer records any complaint, including one made by a relative. Also add "whatever the area" from the post. | `✅ FIR kisi bhi thane mein, chahe ghatna kahin bhi hui ho; peedit mahila ki shikayat mahila adhikari darj karegi` |
| 30 | Caption helplines | "Emergency: 112 · Online stalking: cybercrime.gov.in ya 1930 · Women Helpline: 181 (West Bengal mein nahi)" | PASS | PIB 2239605 ("35 States and UTs except West Bengal") and PIB 2085609. | — |
| 31 | Caption source line | "BNS 2023 (Sec 78) · BNSS 2023 (Sec 173, First Schedule) · PIB (WCD Ministry)" | PASS | Matches post.json. The ministry is correctly WCD. | — |
| 32 | Caption disclaimer, follow line, CTA, hashtags | Boilerplate | PASS | Same as the post. | — |

Carry-over watch item (not a failure): the Criminal Laws (Tamil Nadu Amendment) Bill, 2025 would make Sec 78 stricter in Tamil Nadu (5/7 years, non-bailable). As of the earlier reports it had not received the President's assent. Re-check before publishing.

## Required fixes
1. **l04 voice:** `[clear, confident] पहली बात — अगर कोई आदमी किसी महिला का पीछा करे, और वो साफ़ मना कर दे या साफ़ बेरुख़ी दिखा दे, फिर भी वो आदमी बार-बार संपर्क करे, या करने की कोशिश करे — तो ये स्टॉकिंग है।` (The anchors "पीछा", "साफ़ मना" and "स्टॉकिंग" still exist.)
2. **l04 caption:** `MANA KARNE KE BAAD BHI` → `SAAF MANA YA BERUKHI KE BAAD BHI`
3. **l06 rule line1:** `SAZA: PEHLI BAAR` → `SAZA: PEHLI BAAR DOSHI`
4. **l09 browser sub:** `National Cyber Crime Portal` → `National Cyber Crime Reporting Portal`
5. **Caption hook:** use the replacement in row 23.
6. **Caption ✅1:** use the replacement in row 25.
7. **Caption ✅3:** use the replacement in row 27.
8. **Caption ✅5:** use the replacement in row 29.

OVERALL: FAIL

## Resolution (drafter, 2026-12-25)
All 8 required fixes applied exactly as suggested; also l06 now ends "पाँच साल तक की जेल और जुर्माना". Tamil Nadu amendment re-checked: reported as sent to the President (Jan 2025); no assent found. Script marked verified.
