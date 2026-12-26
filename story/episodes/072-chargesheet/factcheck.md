# Fact-check: Episode 072 "FIR ke baad koi khabar nahi?"

Checked on 2026-12-26: every `lines[].text`, every on-screen `text` / `line1` / `line2` / phone-screen line in `beats` (including the endcard), the `cover`, and `reel_caption.txt`. I checked them against `queue/2026-12-07-1830-072-chargesheet-en/post.json` (verified) and the statute quotes in `reports/week-2026-12-07.md` (072 factcheck and pass 2). Those quotes come from India Code (https://indiacode.nic.in/bitstream/123456789/20099/3/A2023-46.pdf). I could not open indiacode.nic.in again from this session, because the network proxy blocks that host. So I relied on the verbatim quotes in the earlier reports.

Statutory text relied on (verbatim, from the earlier reports):
- **193(1)**: "Every investigation under this Chapter shall be completed without unnecessary delay."
- **193(2)**: investigation of "an offence under sections 64, 65, 66, 67, 68, 70, 71 of the Bharatiya Nyaya Sanhita, 2023 or under sections 4, 6, 8 or section 10 of the Protection of Children from Sexual Offences Act, 2012 shall be completed within two months from the date on which the information was recorded by the officer in charge of the police station."
- **193(3)(i)**: "As soon as the investigation is completed, the officer in charge of the police station shall forward, including through electronic communication to a Magistrate empowered to take cognizance of the offence on a police report, a report…" stating (a) "the names of the parties"; (b) "the nature of the information"; (c) "the names of the persons who appear to be acquainted with the circumstances of the case"; (d) "whether any offence appears to have been committed and, if so, by whom"; (e) "whether the accused has been arrested"; (f) "whether the accused has been released on his bond or bail bond"; and further items.
- **193(3)(ii)**: "the police officer shall, within a period of ninety days, inform the progress of the investigation by any means including through electronic communication to the informant or the victim". The statute does not say when the 90 days start.
- **187(3)**: "no Magistrate shall authorise the detention… for a total period exceeding— (i) ninety days… (ii) sixty days…". This limits custody. It is not a deadline for finishing the investigation.
- **Naming**: Delhi HC, *Irfan v. State*, CRL.M.C. 5062/2025, 29.07.2025: the chargesheet "was accepted as a final report under Section 193 of the BNSS". The post says "Courts call it the chargesheet or final report."

**Is Rahul entitled to a 90-day update?** Yes. Under 193(3)(ii) the duty is owed to "the informant or the victim", and it is not limited to any class of offence. Rahul lodged the FIR (informant) and his bike was stolen (victim), so he qualifies either way. The two-month rule in 193(2) does **not** apply to theft. The script does not suggest it does: l07 is presented as a separate category, which is fine.

## Voice lines

| Item | Text (current) | Verdict | Reason | Replacement |
|---|---|---|---|---|
| l01 | राहुल की बाइक चोरी हुई। एफ़आईआर हो गई... पर महीनों से कोई ख़बर नहीं! | PASS | Story setup, matching the post hook. "Months" fits the 90-day update point. | — |
| l02 | पुलिस केस आख़िर पूरा कब करेगी? और ये चार्जशीट क्या होती है? | PASS | Questions, matching the post hook and hook_q. | — |
| l03 | …जाँच पूरी होने पर, थाना प्रभारी मजिस्ट्रेट को एक रिपोर्ट भेजते हैं — इसे ही चार्जशीट या फ़ाइनल रिपोर्ट कहते हैं। | **FIX** (precision) | Sender and recipient are right: थाना प्रभारी = officer in charge of the police station, and the report goes to the Magistrate (193(3)(i)). The problem is the naming. The statute calls it only "a report". The post rests "chargesheet / final report" on what **courts** call it (Irfan). In the Hindi belt, "फ़ाइनल रिपोर्ट / FR" is also everyday police slang for a *closure* report. So a flat "इसे ही … कहते हैं" can confuse, especially in a theft case where an "FR" usually means the case was closed as untraced. Saying it the way the post does fixes this. | `[friendly, clear] समझो राहुल। जाँच पूरी होने पर, थाना प्रभारी मजिस्ट्रेट को एक रिपोर्ट भेजते हैं — अदालतें इसे चार्जशीट या फ़ाइनल रिपोर्ट कहती हैं।` (cue words "जाँच", "रिपोर्ट", "मजिस्ट्रेट", "चार्जशीट" unchanged) |
| l04 | इसमें होता है — पक्षों के नाम, कौन-कौन मामले की जानकारी रखता लगता है, और क्या कोई अपराध हुआ लगता है — और किसने किया। | **FIX** | The three items are correct ((a), (c), (d)). But "इसमें होता है —" followed by a closed list ending in "और" sounds like the complete contents. It leaves out (b) nature of the information and (e)/(f) arrest or bail status, all of which are in the post's list. Also, "कौन-कौन मामले की जानकारी रखता लगता है" is clumsy Hindi (singular रखता with कौन-कौन), and "जानकारी" clashes with "जानकारी" = the FIR information in l07. Mark the list as examples and tidy the wording. | `[clear] इसमें कई बातें होती हैं, जैसे — पक्षों के नाम, कौन-कौन लोग मामले के तथ्य जानते लगते हैं, और क्या कोई अपराध हुआ लगता है — अगर हाँ, तो किसने किया।` (cue words "पक्षों", "कौन-कौन", "अपराध" unchanged) |
| l05 | पर इसकी कोई डेडलाइन है? | PASS | Question. | — |
| l06 | आम नियम — जाँच बिना ग़ैरज़रूरी देरी के पूरी होनी चाहिए। आरोपी हिरासत में हो, तो साठ और नब्बे दिन की हिरासत-सीमा भी लागू होती है। | **FIX** | Sentence 1 matches 193(1). Sentence 2 has two problems. (1) It answers "is there a deadline?", and "…सीमा भी लागू होती है" ("also applies") makes 60/90 days sound like a second filing deadline. That is the misreading the carousel fix was made to prevent. (2) "साठ **और** नब्बे" suggests both apply. Under 187(3) it is 90 **or** 60, depending on the offence. State plainly that this is a custody limit and not an investigation deadline. | `[clear] आम नियम — जाँच बिना ग़ैरज़रूरी देरी के पूरी होनी चाहिए। आरोपी हिरासत में हो, तो साठ या नब्बे दिन की हिरासत-सीमा होती है — ये हिरासत की सीमा है, जाँच की डेडलाइन नहीं।` (cue words "आम नियम", "देरी", "हिरासत" unchanged. "हिरासत" now occurs three times; the cue should resolve to the first, "हिरासत में") |
| l07 | और रेप से जुड़े अपराधों, और कुछ पॉक्सो अपराधों में — जाँच, जानकारी दर्ज होने के दो महीने के अंदर पूरी होनी चाहिए। | PASS | 193(2): the **investigation** must be completed within two months, counted from when the information was recorded. "रेप से जुड़े" is the post's accepted shorthand for BNS 64–68, 70, 71, and "कुछ पॉक्सो" correctly limits it to 4/6/8/10. The tone is factual and non-graphic, which is fine for sensitivity. | — |
| l08 | अब काम की बात — नब्बे दिन के अंदर, पुलिस को सूचना देने वाले या पीड़ित को जाँच की प्रगति बतानी होगी — किसी भी तरीक़े से, इलेक्ट्रॉनिक भी। | **FIX** (wording) | The substance matches 193(3)(ii): "within a period of ninety days", progress of the investigation, informant or victim, "by any means including through electronic communication". The line rightly gives no start date, because the statute gives none. The problem is that "पुलिस को सूचना देने वाले" naturally parses as "the person who gave information **to the police**". That leaves the sentence with no clear actor, and the listener loses the point that the duty is on the police. Put पुलिस को next to the verb's object and say "informant" in plain words. | `[reassuring] अब काम की बात — नब्बे दिन के अंदर, पुलिस को जाँच की प्रगति, सूचना देने वाले यानी एफ़आईआर कराने वाले, या पीड़ित को बतानी होगी — किसी भी तरीक़े से, इलेक्ट्रॉनिक भी।` (cue words "नब्बे", "प्रगति", "बतानी", "इलेक्ट्रॉनिक" unchanged) |
| l09 | मतलब अपडेट मिलना मेरा हक़ है! | PASS | Rahul is both the informant and the victim. 193(3)(ii) is not limited by offence type, so this is consistent with the statute. The statute frames it as a police duty, so calling it "हक़" is a fair lay paraphrase that matches the post ("Victim kept in the loop"). | — |
| l10 | ऐसे ही अपने हक़ जानने के लिए — AdalatIQ डॉट कॉम। फ्री, किसी भी भाषा में। | PASS | Brand line, not a legal claim. "Free" is in the post caption. The owner has confirmed "किसी भी भाषा में" (see the 075 factcheck). | — |
| l11 | फ़ॉलो करो — अगला एपिसोड जल्द। | PASS | CTA. | — |

## On-screen text (beats, phone, endcard, cover)

| Item | Text (current) | Verdict | Reason | Replacement |
|---|---|---|---|---|
| beat l01 captions | BIKE CHORI! / FIR HO GAYI... / PAR KOI KHABAR NAHI | PASS | Story setup. | — |
| beat l02 captions | CASE POORA KAB? / CHARGESHEET KYA HAI? | PASS | Questions. | — |
| beat l03 caption | JAANCH POORI = REPORT | PASS | 193(3)(i), "as soon as the investigation is completed". | — |
| beat l03 caption | CHARGESHEET / FINAL REPORT | PASS | Label only. With the l03 voice fix, the naming is attributed to courts. | — |
| beat l04 captions | PAKSHON KE NAAM / MAAMLA JAANNE WALE / APRADH HUA? KISNE KIYA? | PASS | Shorthand for (a), (c), (d). After the l04 fix, the voice line marks these as examples. | — |
| beat l04 ref | BNSS 2023 · Sec 193(3) | PASS | The post cites 193(3)(i). 193(3) covers it. | — |
| beat l05 caption | DEADLINE? | PASS | Question (shown only until l06). | — |
| beat l06 rule 1 | AAM NIYAM / GAIR-ZAROORI DERI NAHI | PASS | 193(1). | — |
| beat l06 caption | AAROPI HIRASAT MEIN? 60/90 DIN KI SEEMA | **FIX** | The caption appears right under "DEADLINE?", and "SEEMA" doesn't say what kind of limit it is, so it reads as a 60/90-day deadline to file. The carousel note was fixed to say "custody limits" for this reason. | `AAROPI HIRASAT MEIN? 60/90 DIN KI HIRASAT-SEEMA` (cue word "हिरासत" unchanged) |
| beat l07 caption | RAPE SE JUDE + KUCH POCSO APRADH | PASS | Same as l07. | — |
| beat l07 bignum | 2 MAHINE | PASS | 193(2). | — |
| beat l07 caption | JAANKARI DARJ HONE SE | PASS | "from the date on which the information was recorded". | — |
| beat l07 ref | BNSS 2023 · Sec 193(2) | PASS | | — |
| beat l08 rule 2 line1 | 90 DIN MEIN UPDATE | PASS | 193(3)(ii). | — |
| beat l08 rule 2 line2 | POLICE KO BATANA HOGA | **FIX** | In everyday Hinglish, "police ko batana hoga" most naturally means "**you** must tell the police". That reverses the duty. | `POLICE KI ZIMMEDARI` (on-screen only; the voice cue "बतानी" for at2 is unchanged) |
| beat l08 phone | "Police Station" / "Aapke case ka update:" / "Jaanch jaari hai" / "Shukriya!" | PASS | An illustrative message that fits "by any means including electronic communication". It promises no outcome and doesn't present a format as legally required. | — |
| beat l09 caption | UPDATE = MERA HAQ! | PASS | Same as l09. | — |
| endcard | Agla episode jald! / FOLLOW KARO! / Like & share @adalatiq | PASS | CTA. | — |
| cover | KNOW YOUR RIGHTS / FIR KE BAAD / KOI KHABAR NAHI? | PASS | Question hook, no legal claim. | — |

## Reel caption (reel_caption.txt)

| Item | Text (current) | Verdict | Reason | Replacement |
|---|---|---|---|---|
| Hook | FIR ho gayi, par mahinon se police se koi khabar nahi? 😤 Jaano chargesheet kya hai aur police ko kab tak update dena hota hai 👇 | PASS | "police ko … dena hota hai" correctly puts the duty on the police. | — |
| Series line | AdalatIQ Awareness Series · Episode 2 🎬 | PASS | Matches script.series.ep = 2 (071 is Episode 1). | — |
| ✅1 | Jaanch poori hone par thana prabhari Magistrate ko report bhejte hain, ise chargesheet ya final report kehte hain | **FIX** | Same as l03: attribute the naming to courts. | `✅ Jaanch poori hone par thana prabhari Magistrate ko report bhejte hain, adaalatein ise chargesheet ya final report kehti hain` |
| ✅2 | Isme hota hai: pakshon ke naam, maamle ki jaankari rakhne wale log, kya apradh hua lagta hai aur kisne kiya | **FIX** | Same as l04. The list reads as complete. It also drops "appear to" for witnesses. | `✅ Isme kai baatein hoti hain, jaise: pakshon ke naam, wo log jo maamle ke tathya jaante lagte hain, kya apradh hua lagta hai aur kisne kiya` |
| ✅3 | Aam niyam: jaanch bina gair-zaroori deri ke poori honi chahiye (aaropi hirasat mein ho to 60/90 din ki seema bhi) | **FIX** | Same as l06. "seema bhi", placed under a heading about deadlines, implies a filing deadline. | `✅ Aam niyam: jaanch bina gair-zaroori deri ke poori honi chahiye (aaropi hirasat mein ho to 60/90 din ki hirasat-seema hoti hai, ye jaanch ki deadline nahi)` |
| ✅4 | Rape se jude aur kuch POCSO apradhon mein: jaankari darj hone ke 2 mahine ke andar | **FIX** | The line never says *what* must happen within two months. Following ✅3 and the "update" hook, readers could take it as the chargesheet or the update. 193(2) is about completing the **investigation**. | `✅ Rape se jude aur kuch POCSO apradhon mein: jaanch, jaankari darj hone ke 2 mahine ke andar poori honi chahiye` |
| ✅5 | 90 din ke andar police ko soochna dene wale ya peedit ko jaanch ki pragati batani hogi, electronic tareeke se bhi | **FIX** (wording) | Same parsing problem as l08 ("police ko soochna dene wale" = the person who informed the police). It also drops "by any means". | `✅ 90 din ke andar police ko jaanch ki pragati, soochna dene wale (FIR karane wale) ya peedit ko batani hogi, kisi bhi tareeke se, electronic bhi` |
| Share line | Kisi ka case atka hua hai? Ye reel use bhejo 👇 | PASS | CTA. | — |
| Source | Bharatiya Nagarik Suraksha Sanhita 2023 (Sec 187(3), 193) | PASS | Covers every claim in the caption. Sec 230 isn't used, so it is rightly left out. | — |
| Disclaimer / CTA / link | AI-assisted… / Follow @adalatiq… / adalatiq.com | PASS | Matches house style. | — |
| Hashtags | #Chargesheet #BNSS #KnowYourRights #UPSC #Constitution #Exam #Job #AdalatIQ | PASS | Same as the post, and the ending order is correct. | — |

## Required fixes

1. **l03**: `[friendly, clear] समझो राहुल। जाँच पूरी होने पर, थाना प्रभारी मजिस्ट्रेट को एक रिपोर्ट भेजते हैं — अदालतें इसे चार्जशीट या फ़ाइनल रिपोर्ट कहती हैं।` (cues unchanged)
2. **l04**: `[clear] इसमें कई बातें होती हैं, जैसे — पक्षों के नाम, कौन-कौन लोग मामले के तथ्य जानते लगते हैं, और क्या कोई अपराध हुआ लगता है — अगर हाँ, तो किसने किया।` (cues "पक्षों", "कौन-कौन", "अपराध" unchanged)
3. **l06**: `[clear] आम नियम — जाँच बिना ग़ैरज़रूरी देरी के पूरी होनी चाहिए। आरोपी हिरासत में हो, तो साठ या नब्बे दिन की हिरासत-सीमा होती है — ये हिरासत की सीमा है, जाँच की डेडलाइन नहीं।` (cue "हिरासत" should hit the first occurrence)
4. **l08**: `[reassuring] अब काम की बात — नब्बे दिन के अंदर, पुलिस को जाँच की प्रगति, सूचना देने वाले यानी एफ़आईआर कराने वाले, या पीड़ित को बतानी होगी — किसी भी तरीक़े से, इलेक्ट्रॉनिक भी।` (cues unchanged)
5. **beat l06 caption**: `AAROPI HIRASAT MEIN? 60/90 DIN KI HIRASAT-SEEMA`
6. **beat l08 rule 2 line2**: `POLICE KI ZIMMEDARI`
7. **Caption ✅1**: `✅ Jaanch poori hone par thana prabhari Magistrate ko report bhejte hain, adaalatein ise chargesheet ya final report kehti hain`
8. **Caption ✅2**: `✅ Isme kai baatein hoti hain, jaise: pakshon ke naam, wo log jo maamle ke tathya jaante lagte hain, kya apradh hua lagta hai aur kisne kiya`
9. **Caption ✅3**: `✅ Aam niyam: jaanch bina gair-zaroori deri ke poori honi chahiye (aaropi hirasat mein ho to 60/90 din ki hirasat-seema hoti hai, ye jaanch ki deadline nahi)`
10. **Caption ✅4**: `✅ Rape se jude aur kuch POCSO apradhon mein: jaanch, jaankari darj hone ke 2 mahine ke andar poori honi chahiye`
11. **Caption ✅5**: `✅ 90 din ke andar police ko jaanch ki pragati, soochna dene wale (FIR karane wale) ya peedit ko batani hogi, kisi bhi tareeke se, electronic bhi`

OVERALL: FAIL

## Resolution (drafter, 2026-12-26)
All required fixes applied verbatim. Script marked verified.
