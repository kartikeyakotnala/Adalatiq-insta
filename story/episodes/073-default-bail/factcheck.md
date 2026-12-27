# Fact-check: Episode 073 "Chargesheet nahi aayi? Default bail"

Checked on 2026-12-27: every `lines[].text`, every on-screen `text` / `line1` / `line2` in `beats` (including the endcard), the `cover`, and `reel_caption.txt`. I checked them against `queue/2026-12-08-0930-073-default-bail-en/post.json` (verified) and the verbatim source quotes in `reports/week-2026-12-07.md` (073 factcheck, VERIFIED PASS). I did not open the government sources again. The earlier report quotes them word for word from India Code (BNSS), api.sci.gov.in (Bikramjit Singh) and delhihighcourt.nic.in (Irfan).

Source text relied on (verbatim, from the earlier report):
- **BNSS 187(3)**: "ninety days, where the investigation relates to an offence punishable with death, imprisonment for life or imprisonment for a term of ten years or more"; "sixty days, where the investigation relates to any other offence"; "on the expiry of the said period of ninety days, or sixty days, as the case may be, the accused person shall be released on bail if he is prepared to and does furnish bail"; release is "deemed to be so released under the provisions of Chapter XXXV".
- **Explanation I**: "notwithstanding the expiry of the period specified in sub-section (3), the accused shall be detained in custody so long as he does not furnish bail."
- **Irfan (Delhi HC, 2025)**: "the right to default bail arises only where no final report as contemplated under Section [193]" is filed; Sec 187(3) BNSS is "corresponding to Section 167(2) of the Code of Criminal Procedure, 1973"; "Once however, a charge-sheet is filed, the said right ceases."
- **Bikramjit Singh (SC, 2020)**: "indefeasible right" (para 22); "a fundamental right granted to an accused person to be released on bail once the conditions of the first proviso to Section 167(2) are fulfilled" (para 29); "The accused does not have to make out any grounds for grant of bail" (para 28); application "need not even be in writing" (para 28); UAPA 43-D(2)(b) proviso: "extend the said period up to one hundred and eighty days" (para 13). The earlier report notes that the extension is the court's call, made on the Public Prosecutor's report.

**Does the story imply the son automatically qualifies?** Partly. l01 says only "months" in custody with no chargesheet. Whether the 60- or 90-day limit has passed depends on the offence, and a special law could apply. As written, l09 and the "ABHI ARZI LAGWAO!" caption take for granted that he qualifies. A small fix (l09) makes it conditional.

**"बेल देना" / "BAIL DENE PAR"**: "furnish bail" is the accused's act: executing the bail bond, with or without sureties. In everyday Hindi, "बेल देना" means the *court* granting bail ("कोर्ट ने बेल दे दी"). So "अगर वो बेल देने को तैयार हो" and the on-screen "BAIL DENE PAR" read as "if the court gives bail", which is circular and misleading. Natural, accurate wording is "बेल बॉन्ड भरना". The on-screen equation "SEEMA POORI + CHARGESHEET NAHI = BAIL PAR RIHAAI" also reads as automatic release, when the post says the accused "shall be released… if ready to furnish bail and does so". Showing it as a *right* (HAQ) fixes this.

## Voice lines

| Item | Text (current) | Verdict | Reason | Replacement |
|---|---|---|---|---|
| l01 | शर्मा जी का बेटा महीनों से हिरासत में है... और चार्जशीट अब तक नहीं आई! | PASS | Story setup that matches the post hook. Not a legal claim. | — |
| l02 | वकील साहब ने 'डिफ़ॉल्ट बेल' बोला... ये क्या होता है भाई? | PASS | Question that matches hook_q. | — |
| l03 | …हिरासत की क़ानूनी सीमा पूरी हो जाए, और चार्जशीट दाख़िल न हो — तो आरोपी को बेल पर छोड़ा जाएगा, अगर वो बेल देने को तैयार हो, और दे दे। अदालतें इसे डिफ़ॉल्ट बेल कहती हैं। | **FIX** | The trigger (limit reached + no chargesheet) and "छोड़ा जाएगा" (shall be released) match S1 and 187(3)/Irfan. The problem is "बेल देने को तैयार हो, और दे दे": colloquially that means the court grants bail, not the accused furnishing it (see above). | `[friendly, clear] सुनिए शर्मा जी। हिरासत की क़ानूनी सीमा पूरी हो जाए, और चार्जशीट दाख़िल न हो — तो आरोपी को बेल पर छोड़ा जाएगा, अगर वो बेल बॉन्ड भरने को तैयार हो, और भर दे। अदालतें इसे डिफ़ॉल्ट बेल कहती हैं।` (cue words "सीमा", "चार्जशीट", "बेल" (first: "बेल पर"), "तैयार", "अदालतें" unchanged) |
| l04 | सीमा दो हैं — नब्बे दिन, अगर अपराध की सज़ा मौत, उम्रक़ैद, या दस साल या उससे ज़्यादा हो। बाक़ी सभी अपराधों में — साठ दिन। | **FIX** (precision + grammar) | 187(3) says "**punishable with** death, imprisonment for life or imprisonment for a term of ten years or more". "अपराध की सज़ा … हो" can be heard as the sentence actually given. "सज़ा हो सकती हो" matches "punishable with", and "क़ैद" matches "imprisonment for a term". "सीमा दो हैं" is ungrammatical; it should be "सीमाएँ दो हैं". The 60-day half is correct. | `[clear] सीमाएँ दो हैं — नब्बे दिन, अगर अपराध में मौत, उम्रक़ैद, या दस साल या उससे ज़्यादा की क़ैद की सज़ा हो सकती हो। बाक़ी सभी अपराधों में — साठ दिन।` (cue words "नब्बे", "मौत", "बाक़ी" unchanged) |
| l05 | सुप्रीम कोर्ट के मुताबिक़, शर्तें पूरी होने पर ये अनुच्छेद इक्कीस के तहत मौलिक अधिकार है। इसके लिए कोई और वजह दिखाने की ज़रूरत नहीं। | PASS | Matches S3 and para 29 ("fundamental right … once the conditions … are fulfilled"), with the condition kept. Para 28: no other grounds needed. Leaving out the word "indefeasible" is fine. | — |
| l06 | तो अर्ज़ी कब देनी है? | PASS | Question. | — |
| l07 | सीमा पूरी होते ही — चार्जशीट आने से पहले! अर्ज़ी लिखित होना भी ज़रूरी नहीं। अगर दावा किए बिना चार्जशीट आ गई — तो ये हक़ ख़त्म। | **FIX** (grammar) | Substance matches S4: apply once the period expires and before the chargesheet; need not be in writing (para 28); the right ends if the chargesheet is filed before it is claimed (Sanjay Dutt / Kapil Wadhawan via Irfan). "अर्ज़ी लिखित होना" is ungrammatical; it needs "का". | `[urgent, clear] सीमा पूरी होते ही — चार्जशीट आने से पहले! अर्ज़ी का लिखित होना भी ज़रूरी नहीं। अगर दावा किए बिना चार्जशीट आ गई — तो ये हक़ ख़त्म।` (cue words "पहले", "लिखित", "दावा" unchanged) |
| l08 | हाँ, बेल देनी ही होगी — तब तक आरोपी हिरासत में ही रहेगा। और कुछ ख़ास क़ानूनों में, जैसे यूएपीए, ये अवधि एक सौ अस्सी दिन तक बढ़ाई जा सकती है। | **FIX** | (1) "बेल देनी" has the same court-grants ambiguity as l03. "तब तक" has no "जब तक" and so no reference point. Explanation I: detained "so long as he does not furnish bail". (2) "कुछ ख़ास क़ानूनों में, जैसे यूएपीए, ये अवधि 180 दिन तक" applies the 180-day figure to special laws in general. The post says special laws "change the limits" and gives 180 days only for the UAPA. "बढ़ाई जा सकती है" (passive, can be) is fine and does not overstate who extends it or how. | `[clear] लेकिन ध्यान रहे — बेल बॉन्ड भरना ही होगा; जब तक नहीं भरा जाता, आरोपी हिरासत में ही रहेगा। और कुछ ख़ास क़ानूनों में सीमा अलग होती है — जैसे यूएपीए में ये अवधि एक सौ अस्सी दिन तक बढ़ाई जा सकती है।` (cue words "बेल", "हिरासत", "ख़ास", "एक सौ अस्सी" unchanged) |
| l09 | अब तुरंत वकील साहब से अर्ज़ी लगवाता हूँ! | **FIX** | Implies the son automatically qualifies. "Months" may not yet be past the 90-day limit, and the offence category and any special law are unknown. Make it conditional and keep the lawyer in the loop. | `[relieved, determined] अब तुरंत वकील साहब से बात करता हूँ — सीमा पूरी हो गई हो, तो चार्जशीट से पहले अर्ज़ी!` (no word cues in this beat) |
| l10 | ऐसे ही अपने हक़ जानने के लिए — AdalatIQ डॉट कॉम। फ्री, किसी भी भाषा में। | PASS | Brand line, not a legal claim. The same line is used in 070–075, and the owner confirmed "किसी भी भाषा में" (075/072 factchecks). | — |
| l11 | फ़ॉलो करो — अगला एपिसोड जल्द। | PASS | CTA. | — |

## On-screen text (beats)

| Item | Text (current) | Verdict | Reason | Replacement |
|---|---|---|---|---|
| beat l01 caption 1 | MAHINON SE HIRASAT... | PASS | Story. | — |
| beat l01 caption 2 | CHARGESHEET NAHI AAYI! | PASS | Story. | — |
| beat l02 caption | "DEFAULT BAIL"?? | PASS | — | — |
| beat l03 caption | SEEMA POORI + CHARGESHEET NAHI | PASS | Trigger as in S1 / Irfan. | — |
| beat l03 caption | = BAIL PAR RIHAAI | **FIX** | The equation reads as automatic release. Release depends on furnishing bail, and the right has to be claimed before the chargesheet. Show it as a right. | `= BAIL PAR RIHAAI KA HAQ` (cue "बेल" unchanged) |
| beat l03 caption | BAIL DENE PAR | **FIX** | Reads as "when (the court) gives bail", which is circular. The condition is the accused furnishing bail. | `BAIL BOND BHARNE PAR` (cue "तैयार" unchanged) |
| beat l03 caption | DEFAULT BAIL | PASS | — | — |
| beat l03 ref | BNSS 2023 · Sec 187(3) | PASS | — | — |
| beat l04 | DO SEEMAYEIN / 90 DIN / MAUT / UMRAQAID / 10+ SAAL / 60 DIN / BAAKI SABHI APRADH | PASS | Same compression as the post caption ("death, life or 10+ years"). The spoken line now carries the exact wording. | — |
| beat l05 | SUPREME COURT / ART. 21: MAULIK ADHIKAR / KOI AUR VAJAH ZAROORI NAHI / Bikramjit Singh v. State of Punjab, 2020 | PASS | Matches S3. The spoken line keeps the "once conditions are met" qualifier. Optional nit: the ref could add "(CrPC 167(2))", as the post's note does. | — |
| beat l06–07 | ARZI KAB? | PASS | — | — |
| beat l06–07 rule 1 | CHARGESHEET SE PEHLE / ARZI DO (LIKHIT ZAROORI NAHI) | PASS | Matches S4. | — |
| beat l06–07 caption | DAAWA NAHI KIYA? HAQ KHATAM | **FIX** | Overstates. Not claiming does not by itself end the right. It ends only when the chargesheet is filed before a claim is made. | `BINA DAAWA CHARGESHEET AAYI? HAQ KHATAM` (cue "दावा" unchanged) |
| beat l08 rule 2 line1 | BAIL DENI HOGI | **FIX** | Same "bail dena" ambiguity. | `BAIL BOND BHARNA HOGA` (cue "बेल" unchanged) |
| beat l08 rule 2 line2 | TAB TAK HIRASAT JAARI | **FIX** | "Tab tak" with no reference point. Explanation I: custody continues so long as bail is not furnished. | `NAHI BHARA TO HIRASAT JAARI` (cue "हिरासत" unchanged) |
| beat l08 caption | KHAAS KAANOON: UAPA | **FIX** | Together with the bignum "180 DIN TAK", it reads as a flat 180-day limit under special laws. The post says the UAPA period "can be extended up to 180 days". | `UAPA MEIN BADH SAKTI HAI` (cue "ख़ास" unchanged) |
| beat l08 bignum | 180 DIN TAK | PASS | Correct once the caption above is fixed. | — |
| beat l09 caption | ABHI ARZI LAGWAO! | **FIX** | A blanket instruction that implies everyone in custody qualifies right now. | `SEEMA POORI? TURANT ARZI!` |
| endcard | Agla episode jald! / FOLLOW KARO! / Like & share @adalatiq | PASS | CTA. | — |
| cover | KNOW YOUR RIGHTS / CHARGESHEET / NAHI AAYI? | PASS | Story hook. | — |

## Reel caption

| Item | Text (current) | Verdict | Reason | Replacement |
|---|---|---|---|---|
| Hook | Ghar ka koi hirasat mein hai aur chargesheet abhi tak nahi aayi? 😟 "Default bail" ke baare mein jaano 👇 | PASS | — | — |
| Series line | AdalatIQ Awareness Series · Episode 3 🎬 | PASS | — | — |
| ✅ 1 | …to aaropi bail par chhoda jaayega, agar wo bail dene ko taiyaar ho aur de de. Adaalatein ise default bail kehti hain | **FIX** | Same "bail dena" ambiguity as l03. | `✅ Hirasat ki kaanooni seema poori ho jaaye aur chargesheet na aaye, to aaropi bail par chhoda jaayega, agar wo bail bond bharne ko taiyaar ho aur bhar de. Adaalatein ise default bail kehti hain` |
| ✅ 2 | Seema: 90 din, agar apradh ki saza maut, umraqaid ya 10 saal ya zyada ho; baaki sabhi apradhon mein 60 din | **FIX** | "Punishable with" precision, as in l04. | `✅ Seema: 90 din, agar apradh mein maut, umraqaid ya 10 saal ya zyada ki qaid ki saza ho sakti ho; baaki sabhi apradhon mein 60 din` |
| ✅ 3 | Supreme Court: sharten poori hone par ye Article 21 ke tahat maulik adhikaar hai, koi aur vajah dikhaane ki zaroorat nahi | PASS | Matches S3. | — |
| ✅ 4 | Arzi seema poori hote hi, chargesheet aane se pehle do; likhit hona bhi zaroori nahi | PASS | Matches S4. | — |
| ✅ 5 | Daawa kiye bina chargesheet aa gayi to ye haq khatam | PASS | Matches S4. | — |
| ✅ 6 | Bail deni hogi, tab tak hirasat jaari rahegi | **FIX** | "Bail dena" ambiguity, and "tab tak" has no reference point (Explanation I). | `✅ Bail bond bharna hoga; jab tak nahi bhara jaata, hirasat jaari rahegi` |
| ✅ 7 | Kuch khaas kaanoonon jaise UAPA mein ye avadhi 180 din tak badhaayi ja sakti hai | **FIX** | Applies 180 days to special laws in general, as in l08. | `✅ Kuch khaas kaanoonon mein seema alag hoti hai; jaise UAPA mein ye avadhi 180 din tak badhaayi ja sakti hai` |
| Share line | Kisi ke ghar ka sadasya hirasat mein hai? Ye reel unhe bhejo 👇 | PASS | — | — |
| Source | BNSS 2023 (Sec 187(3), Explanation I) · Supreme Court, Bikramjit Singh v. State of Punjab (2020) | PASS | Matches the post sources. | — |
| Disclaimer / follow / Ask AdalatIQ / hashtags | … #UPSC #Constitution #Exam #Job #AdalatIQ | PASS | Standard ending, in the correct order. | — |

## Required fixes (summary)
1. l03: "बेल देने को तैयार हो, और दे दे" → "बेल बॉन्ड भरने को तैयार हो, और भर दे"
2. l04: full replacement above ("सीमाएँ दो हैं … की क़ैद की सज़ा हो सकती हो।")
3. l07: "अर्ज़ी लिखित होना" → "अर्ज़ी का लिखित होना"
4. l08: full replacement above
5. l09: full replacement above
6. On-screen: "= BAIL PAR RIHAAI" → "= BAIL PAR RIHAAI KA HAQ"; "BAIL DENE PAR" → "BAIL BOND BHARNE PAR"; "DAAWA NAHI KIYA? HAQ KHATAM" → "BINA DAAWA CHARGESHEET AAYI? HAQ KHATAM"; "BAIL DENI HOGI" → "BAIL BOND BHARNA HOGA"; "TAB TAK HIRASAT JAARI" → "NAHI BHARA TO HIRASAT JAARI"; "KHAAS KAANOON: UAPA" → "UAPA MEIN BADH SAKTI HAI"; "ABHI ARZI LAGWAO!" → "SEEMA POORI? TURANT ARZI!"
7. Caption ✅1, ✅2, ✅6, ✅7: replacements above

No beat cue word is removed by any replacement.

OVERALL: FAIL

## Resolution (drafter, 2026-12-27)
All required fixes applied verbatim. Script marked verified.
