# Fact-check: Episode 071 "Police ne kaha: jaanch nahi kar sakte"

Checked on 2026-12-26: every `lines[].text`, every on-screen `text` / `line1` / `line2` in `beats` (including the endcard), the `cover`, and `reel_caption.txt`. I checked them against `queue/2026-12-07-0930-071-cognizable-offence-en/post.json` (verified) and the BNSS quotes in `reports/week-2026-12-07.md` (071 factcheck and pass 2). Those quotes come from India Code: https://indiacode.nic.in/bitstream/123456789/20099/3/A2023-46.pdf

Statutory text relied on (verbatim, from the earlier reports):
- **2(1)(g)**: police officer "may, in accordance with the First Schedule or under any other law for the time being in force, arrest without warrant"
- **2(1)(o)**: "a police officer has no authority to arrest without warrant"
- **2(1)(h)**: "any allegation made orally or in writing to a Magistrate… that some person, whether known or unknown, has committed an offence"
- **173(1)**: information "irrespective of the area where the offence is committed, may be given orally or by electronic communication to an officer in charge of a police station"
- **174(1)**: officer in charge "shall enter or cause to be entered the substance of the information in a book… (i) refer the informant to the Magistrate; (ii) forward the daily diary report of all such cases fortnightly to the Magistrate"
- **174(2)**: "No police officer shall investigate a non-cognizable case without the order of a Magistrate having power to try such case or commit the case for trial."
- **174(3)**: an ordered investigation has the same powers as in a cognizable case "(except the power to arrest without warrant)"
- **174(4)**: "Where a case relates to two or more offences of which at least one is cognizable, the case shall be deemed to be a cognizable case, notwithstanding that the other offences are non-cognizable."
- **175(1)**: officer in charge "may, without the order of a Magistrate, investigate any cognizable case which a Court having jurisdiction over the local area within the limits of such station would have power to inquire into or try"

## Voice lines

| Item | Text (current) | Verdict | Reason | Replacement |
|---|---|---|---|---|
| l01 | राहुल थाने पहुँचा... और पुलिस ने कहा — हम जाँच नहीं कर सकते! | PASS | Matches the post hook. It is only the story's setup. | — |
| l02 | बोले, ये नॉन-कॉग्निज़ेबल मामला है... मजिस्ट्रेट के ऑर्डर के बिना कुछ नहीं होगा। ये क्या होता है यार? | **FIX** | "कुछ नहीं होगा" ("nothing will happen") overstates the case. It also paints the police as doing nothing. Under Sec 174(1), even in a non-cognizable case the police *must* record the information and refer the informant, and the post's hook only says police can't **investigate**. The line also contradicts l07. A bare "बोले" at the start of the line is abrupt for a listener. | `[confused, frustrated] वो बोले, ये नॉन-कॉग्निज़ेबल मामला है... मजिस्ट्रेट के ऑर्डर के बिना जाँच नहीं होगी। ये क्या होता है यार?` (cue words "नॉन-कॉग्निज़ेबल", "मजिस्ट्रेट", "क्या" unchanged) |
| l03 | घबराओ मत, राहुल। अपराध दो तरह के होते हैं — कॉग्निज़ेबल और नॉन-कॉग्निज़ेबल। | PASS | Under 2(1)(g) and 2(1)(o), every offence is one or the other, so the split into two is accurate. | — |
| l04 | पहला — कॉग्निज़ेबल, यानी संज्ञेय अपराध। इसमें पुलिस बिना वारंट गिरफ़्तार कर सकती है। | PASS | 2(1)(g). "कर सकती है" correctly keeps "may". संज्ञेय is the standard Hindi term. | — |
| l05 | और थाना प्रभारी, अपने इलाके के ऐसे मामलों की जाँच, मजिस्ट्रेट के ऑर्डर के बिना कर सकते हैं। | PASS | 175(1). "थाना प्रभारी" = officer in charge of a police station, not just any station officer. "अपने इलाके" keeps the station's-area limit that the carousel pass 1 and pass 2 fixes added. "कर सकते हैं" keeps "may". (Optional: "अपने थाने के इलाके" is a little more precise. Not required.) | — |
| l06 | दूसरा — नॉन-कॉग्निज़ेबल, यानी असंज्ञेय। इसमें पुलिस बिना वारंट गिरफ़्तार नहीं कर सकती। | PASS | 2(1)(o). असंज्ञेय is correct. | — |
| l07 | पुलिस आपकी जानकारी का सार रजिस्टर में दर्ज करेगी, और आपको मजिस्ट्रेट के पास भेजेगी। | **FIX** | The first half matches 174(1) ("substance of the information in a book"; "रजिस्टर" is acceptable for "book"). The second half, "आपको मजिस्ट्रेट के पास भेजेगी", can be heard as "police will send or forward you/your case to the Magistrate". The law says police **refer the informant**: they tell you to go to the Magistrate, and you then approach the Magistrate yourself (see l10). A listener could wrongly wait for police to forward the matter. | `[explaining] पुलिस आपकी जानकारी का सार रजिस्टर में दर्ज करेगी, और आपको मजिस्ट्रेट के पास जाने को कहेगी।` (beat cue: change `"word": "भेजेगी"` to `"word": "कहेगी"`) |
| l08 | मजिस्ट्रेट के ऑर्डर के बिना, पुलिस ऐसे मामले की जाँच नहीं कर सकती। और ऑर्डर मिलने पर भी, बिना वारंट गिरफ़्तारी नहीं। | PASS | 174(2), 174(3). Leaving out "Magistrate with power to try / commit" is acceptable, as the post's caption does the same. | — |
| l09 | तो मेरा अगला कदम? | PASS | Question, not a claim. | — |
| l10 | मजिस्ट्रेट! आप मजिस्ट्रेट से शिकायत कर सकते हैं — मुँह से या लिखकर — चाहे आरोपी पता हो या न हो। | **FIX** (wording) | The law is right: 2(1)(h), complaint **to a Magistrate**, oral or written, "known or unknown" → "आरोपी पता हो या न हो". But "मुँह से शिकायत" sounds unnatural and slightly crude in Hindi. "बोलकर" is the natural spoken word for "orally". | `[helpful] मजिस्ट्रेट! आप मजिस्ट्रेट से शिकायत कर सकते हैं — बोलकर या लिखकर — चाहे आरोपी पता हो या न हो।` (cues "मजिस्ट्रेट", "लिखकर", "चाहे" unchanged) |
| l11 | और याद रखो — एक केस में कई अपराध हों, और उनमें से एक भी कॉग्निज़ेबल हो, तो पूरा केस कॉग्निज़ेबल माना जाएगा। | **FIX** | 174(4) says "two or more offences". "कई" ("several/many") suggests three or more, so a listener with two offences (one cognizable, one not) may think the rule doesn't apply. The rest matches ("एक भी" = at least one; "माना जाएगा" = deemed). | `[punchy] और याद रखो — एक केस में दो या ज़्यादा अपराध हों, और उनमें से एक भी कॉग्निज़ेबल हो, तो पूरा केस कॉग्निज़ेबल माना जाएगा।` (beat cues: change the three `"word": "कई"` to `"word": "दो"`; "पूरा" unchanged) |
| l12 | अब समझ आया! सीधे मजिस्ट्रेट। | PASS | Matches post slide 6, "Your next step: the Magistrate", for a non-cognizable case. | — |
| l13 | ऐसे ही अपने हक़ जानने के लिए — AdalatIQ डॉट कॉम। फ्री, किसी भी भाषा में। | PASS | Brand line, not a legal claim. "Free" is in the post caption. The owner has confirmed "किसी भी भाषा में" (see 075 factcheck). | — |
| l14 | फ़ॉलो करो — अगला एपिसोड जल्द। | PASS | — | — |

## On-screen text (beats, endcard, cover)

| Item | Text (current) | Verdict | Reason | Replacement |
|---|---|---|---|---|
| beat l01 caption | THANE MEIN... | PASS | — | — |
| beat l01 caption | "JAANCH NAHI KAR SAKTE!" | PASS | Quotes the police (hook). | — |
| beat l02 caption | NON-COGNIZABLE?? | PASS | — | — |
| beat l02 caption | MAGISTRATE KA ORDER? | PASS | — | — |
| beat l03 caption | APRADH: 2 TARAH KE | PASS | Same as l03. | — |
| beat l03 bignum | 2 | PASS | — | — |
| beat l03 captions | COGNIZABLE / NON-COGNIZABLE | PASS | — | — |
| beat l04 rule line1 | COGNIZABLE (SANGYEY) | PASS | Transliteration of संज्ञेय. | — |
| beat l04 rule line2 | BINA WARRANT ARREST | PASS | Short label. The voice line carries "may". | — |
| beat l04 caption | BNSS 2023 · Sec 2(1)(g) | PASS | Correct section. | — |
| beat l05 caption | SEEDHE JAANCH | PASS | Same as post slide 3, "act straight away". The station's-area limit is said aloud in l05. | — |
| beat l05 caption | MAGISTRATE ORDER ZAROORI NAHI | PASS | 175(1). | — |
| beat l06 rule line1 | NON-COGNIZABLE (ASANGYEY) | PASS | — | — |
| beat l06 rule line2 | BINA WARRANT ARREST NAHI | PASS | 2(1)(o). | — |
| beat l06 caption | BNSS 2023 · Sec 2(1)(o) | PASS | Correct section. | — |
| beat l07 caption | REGISTER MEIN DARJ | PASS | 174(1). | — |
| beat l07 caption | MAGISTRATE KE PAAS BHEJENGE | **FIX** | Same problem as l07: it reads as police forwarding you or your case. Police refer the informant. | `MAGISTRATE KE PAAS JAANE KO KAHENGE` (cue `"word": "कहेगी"`, as in l07) |
| beat l08 caption | ORDER KE BINA JAANCH NAHI | PASS | 174(2). | — |
| beat l08 caption | ARREST KE LIYE WARRANT ZAROORI | PASS | 174(3), 2(1)(o). | — |
| beat l09 caption | AGLA KADAM? | PASS | — | — |
| beat l10 rule line1 | AGLA KADAM: MAGISTRATE | PASS | Post slide 6. | — |
| beat l10 rule line2 | SHIKAYAT MUNH SE YA LIKH KAR | **FIX** | Keep it consistent with the l10 wording fix ("orally" → बोलकर). | `SHIKAYAT BOLKAR YA LIKHKAR` |
| beat l10 caption | AAROPI PATA HO YA NA HO | PASS | 2(1)(h), "known or unknown". | — |
| beat l11 caption | EK CASE, KAI APRADH? | **FIX** | Same as l11: the law says "two or more". | `EK CASE, 2 YA ZYADA APRADH?` |
| beat l11 caption | 1 BHI COGNIZABLE = POORA CASE COGNIZABLE | PASS | 174(4). | — |
| beat l12 caption | SEEDHE MAGISTRATE! | PASS | Same as l12. | — |
| endcard | Agla episode jald! / FOLLOW KARO! / Like & share @adalatiq | PASS | Not legal claims. | — |
| cover tag | KNOW YOUR RIGHTS | PASS | — | — |
| cover title1/title2 | POLICE NE KAHA / JAANCH NAHI? | PASS | Hook, put as a question. Implies no wrongdoing. | — |
| title (meta) | Police ne kaha: jaanch nahi kar sakte | PASS | — | — |

## Reel caption

| Item | Text (current) | Verdict | Reason | Replacement |
|---|---|---|---|---|
| Opener | Thane gaye aur police ne bola "hum jaanch nahi kar sakte"? 😳 Ho sakta hai maamla non-cognizable ho. Ghabraao mat, rasta hai 👇 | PASS | Hedges with "ho sakta hai", like the post's "may be". | — |
| Series line | AdalatIQ Awareness Series · Episode 1 🎬 | PASS | Matches `series.ep` = 1. | — |
| ✅1 | Cognizable (sangyey): police bina warrant arrest kar sakti hai | PASS | 2(1)(g). | — |
| ✅2 | Cognizable case mein thana prabhari apne ilaake ke maamle ki jaanch bina Magistrate ke order ke kar sakte hain | PASS | 175(1). Officer in charge plus the station's-area limit. | — |
| ✅3 | Non-cognizable (asangyey): police ko bina warrant arrest ka adhikaar nahi | PASS | 2(1)(o), "no authority". | — |
| ✅4 | Non-cognizable mein police jaankari ka saar register mein darj karke aapko Magistrate ke paas bhejegi | **FIX** | Same as l07: "bhejegi" suggests the police forward you or the case. They refer you. | `✅ Non-cognizable mein police jaankari ka saar register mein darj karke aapko Magistrate ke paas jaane ko kahegi` |
| ✅5 | Magistrate ke order ke bina jaanch nahi; order ke baad bhi bina warrant arrest nahi | PASS | 174(2), 174(3). | — |
| ✅6 | Agla kadam: Magistrate se shikayat, munh se ya likh kar, aaropi pata ho ya na ho | **FIX** | Wording, to match the l10 fix. | `✅ Agla kadam: Magistrate se shikayat, bolkar ya likhkar, aaropi pata ho ya na ho` |
| ✅7 | Ek case mein kai apradh aur ek bhi cognizable? Poora case cognizable maana jaayega | **FIX** | 174(4) says "two or more". | `✅ Ek case mein do ya zyada apradh aur ek bhi cognizable? Poora case cognizable maana jaayega` |
| Tag line | Kisi dost ke saath ye hua hai? Use tag karo 👇 | PASS | — | — |
| Source | Bharatiya Nagarik Suraksha Sanhita 2023 (Sec 2(1)(g), 2(1)(h), 2(1)(o), 173, 174, 175) | PASS | Matches the post's sources. | — |
| Disclaimer | AI-assisted, for general awareness only, not legal advice. Speak to a lawyer for your case. | PASS | — | — |
| Follow / Ask lines | 👉 Follow @adalatiq … / Stuck with a legal problem? Ask AdalatIQ free → adalatiq.com | PASS | — | — |
| Hashtags | #KnowYourRights #BNSS #Police #UPSC #Constitution #Exam #Job #AdalatIQ | PASS | Same as the post. | — |

## Other checks
- **Police wrongdoing:** after the l02 fix, nothing implies misconduct. The script presents the police's response as lawful under 174(2), which matches the post.
- **Omissions (acceptable):** 173(1) (information may be given at any station whatever the area), the fortnightly diary report, and "Magistrate with power to try / commit" are left out. Nothing left out makes a remaining claim false.
- **Hindi terms:** संज्ञेय / असंज्ञेय and थाना प्रभारी are correct and natural.

## Required fixes (summary)
1. l02: `[confused, frustrated] वो बोले, ये नॉन-कॉग्निज़ेबल मामला है... मजिस्ट्रेट के ऑर्डर के बिना जाँच नहीं होगी। ये क्या होता है यार?`
2. l07: `[explaining] पुलिस आपकी जानकारी का सार रजिस्टर में दर्ज करेगी, और आपको मजिस्ट्रेट के पास जाने को कहेगी।`. Also change the beat cue "भेजेगी" → "कहेगी".
3. beat l07 caption: `MAGISTRATE KE PAAS JAANE KO KAHENGE`
4. l10: `[helpful] मजिस्ट्रेट! आप मजिस्ट्रेट से शिकायत कर सकते हैं — बोलकर या लिखकर — चाहे आरोपी पता हो या न हो।`
5. beat l10 rule line2: `SHIKAYAT BOLKAR YA LIKHKAR`
6. l11: `[punchy] और याद रखो — एक केस में दो या ज़्यादा अपराध हों, और उनमें से एक भी कॉग्निज़ेबल हो, तो पूरा केस कॉग्निज़ेबल माना जाएगा।`. Also change the three beat cues "कई" → "दो".
7. beat l11 caption: `EK CASE, 2 YA ZYADA APRADH?`
8. Reel caption ✅4: `✅ Non-cognizable mein police jaankari ka saar register mein darj karke aapko Magistrate ke paas jaane ko kahegi`
9. Reel caption ✅6: `✅ Agla kadam: Magistrate se shikayat, bolkar ya likhkar, aaropi pata ho ya na ho`
10. Reel caption ✅7: `✅ Ek case mein do ya zyada apradh aur ek bhi cognizable? Poora case cognizable maana jaayega`

OVERALL: FAIL

## Resolution (drafter, 2026-12-26)
All 10 required fixes applied verbatim, plus the optional l05 wording. Script marked verified.
