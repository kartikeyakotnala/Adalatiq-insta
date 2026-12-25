# Fact-check — Episode 075 "Sikka band ho gaya?"

Checked: `script.json` (all `lines`, every `caption`, `rule`, `browser`, `counter`, `cover`, `endcard` text), `reel_caption.txt`, against `queue/2026-12-09-0930-075-coins-notes-refused-en/post.json` and the official sources it names. Checked on 2026-12-25.

Official sources opened. Direct curl to rbi.org.in is blocked by the network proxy, so pages were read through WebFetch. Quotes are verbatim where the tool returned them, and marked *(paraphrase of official text)* where it did not.

- **[FAQ-CUR]** RBI FAQs on Indian Currency, updated 15 Apr 2025 — https://rbi.org.in/Scripts/FAQView.aspx?Id=136
- **[PR-2018]** RBI press release, 17 Jan 2018, "RBI reiterates legal tender status of ₹ 10 coins of different designs" — https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=42887
- **[MD]** RBI Master Direction – Facility for Exchange of Notes and Coins, 1 Apr 2026 — https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13362
- **[IOS-FAQ]** RB-Integrated Ombudsman Scheme 2026 FAQs (updated 1 Jul 2026) — https://rbi.org.in/scripts/FAQView.aspx?Id=153
- **[IOS-FAQ-HI]** Hindi version of the same FAQs — https://rbi.org.in/commonman/Hindi/Scripts/FAQs.aspx?Id=3407
- **[CA]** Coinage Act, 2011, Sec 6 — https://www.indiacode.nic.in/bitstream/123456789/2112/1/A201111.pdf

## Claims table

| # | Where | Claim | Verdict | Evidence |
|---|---|---|---|---|
| 1 | l01, caption "₹10 KA SIKKA...", stamp "NAHI CHALEGA!" | Setup: shopkeeper says the ₹10 coin won't work | Fiction (OK) | Story premise only; no claim about law. The real-world problem is confirmed by [PR-2018]: traders and the public in some places hesitate to accept ₹10 coins, suspecting they are not genuine *(paraphrase of official text)*. |
| 2 | l02, caption "\"SIKKA BAND HO GAYA!\"", l03, caption "BAND??!", cover "SIKKA BAND / HO GAYA?" | Sharma ji claims the coin is discontinued | Fiction (OK). Shown as a false claim, put as a question, and rebutted | Rebutted in l05 and l10. No ₹10 coin has been withdrawn: [FAQ-CUR] F-Q5 says all ₹10 coins minted by GoI are legal tender. |
| 3 | l04, captions "KYA SACH MEIN?", "AAIYE SAMJHATI HOON" | Rhetorical question | OK (not a claim) | — |
| 4 | l05; rule 1 "Sab ₹10 ke sikke / VALID HAIN"; caption "₹ wala bhi, bina ₹ wala bhi"; cover stamp "VALID!"; reel caption ✅1 | (a) All ₹10 coins are valid, with and without the rupee symbol | **VERIFIED** | [FAQ-CUR] F-Q5: *"Is ₹10 coin "without rupee symbol" a legal tender?"* The answer is yes: all ₹10 coins minted by the Government of India are legal tender, *"(with/without the Rupee symbol)"*. [PR-2018]: *"All these coins are legal tender and can be accepted for transactions"* (14 designs). post.json slide 4: "All ₹10 coins minted by the Government, with or without the rupee symbol, are legal tender." *Implicit condition:* coins must not be defaced or underweight ([CA] proviso). Omitting it is acceptable for a reel. |
| 5 | l06; caption "RBI: BINA JHIJHAK LO!" | (b) RBI said people should accept coins without hesitation | **VERIFIED** | [FAQ-CUR] F-Q8: the public is asked *"to accept coins as legal tender in all their transactions without any hesitation"*. [PR-2018] repeats the 20 Nov 2016 appeal to keep accepting ₹10 coins as legal tender "without any hesitation" *(paraphrase of official text)*. post.json slide 4: "RBI asks the public to accept coins **without any hesitation.**" This is an RBI appeal, not a legal mandate, and the script correctly words it as "RBI said". |
| 6 | l07; rule 2 "₹1 aur usse bade sikke / ₹1,000 TAK LEGAL TENDER"; coins labelled 1/5/10; bignum "₹1,000"; reel caption ✅2 | (c) Coins of ₹1 and above are legal tender for payments up to ₹1,000 | **VERIFIED** | [FAQ-CUR] A-Q2: *"Coin of any denomination not lower than one rupee shall be legal tender for any sum not exceeding one thousand rupee"*. [CA] Sec 6(1)(a): coins "not lower than one rupee" are legal tender for sums up to ₹1,000. post.json slide 2: "₹1 coin and above: for any sum up to ₹1,000". The ₹1, ₹5 and ₹10 coins shown are all ≥ ₹1, so this is correct. |
| 7 | l08; rule 3 "BANK SIKKE LENE SE / MANA NAHI KAR SAKTA"; reel caption ✅3 | (d) A bank cannot refuse to accept coins | **VERIFIED** | [MD] Para 1.5: *"None of the bank branches shall refuse to accept coins and/ or small denomination notes tendered at their counters."* [FAQ-CUR] F-Q8: *"the Reserve Bank has instructed the banks to accept coins for transactions and exchange at all their branches."* post.json slide 6: "No bank branch shall refuse coins…" |
| 8 | l09 (first clause) "मना करे, तो पहले बैंक में शिकायत करो"; caption "1. PEHLE BANK MEIN SHIKAYAT" | (e) If refused, first complain to the bank | **VERIFIED in substance. The spoken wording is ambiguous (see fix 1)** | [IOS-FAQ] Q17: *"The complainant must first approach the concerned Regulated Entity."* post.json slide 7: "First, complain to your bank". **Problem:** the spoken line has no subject. In a reel about a *shopkeeper* refusing, "मना करे" can be heard as "if (the shopkeeper) refuses". That would tell viewers a shop's refusal goes to the bank or the RBI Ombudsman, which is false: the Ombudsman handles complaints against regulated entities only. The on-screen text and the reel caption ("Bank ne mana kiya?") are clear. The voice line is not. |
| 9 | l09 (second clause) "तीस दिन में जवाब न मिले, तो आरबीआई लोकपाल"; caption "2. 30 DIN MEIN JAWAB NAHI?"; caption "RBI OMBUDSMAN"; reel caption | (e) No reply within 30 days → RBI Ombudsman | **VERIFIED** (incomplete but not false) | [IOS-FAQ] Q17: *"A complaint can be filed before the RBI Ombudsman if the complainant has not received any reply within 30 days"*. [FAQ-CUR] F-Q10: complaints *"not replied to within a period of 30 days by the bank may approach the RBI Ombudsman"*. Not mentioned: the other ground (unhappy with the bank's reply) and the 90-day filing limit ([IOS-FAQ] Q17: *"within 90 days from the date on which the above timeline expires"*). The omission is acceptable for a reel. Terminology: the current official Hindi FAQ [IOS-FAQ-HI] uses *"ओम्बड्समैन"* ("रिज़र्व बैंक - एकीकृत ओम्बड्समैन योजना, 2026"), not "लोकपाल". In general Hindi, "लोकपाल" also means the anti-corruption Lokpal. On-screen "RBI OMBUDSMAN" reduces the risk (see recommendation R1). |
| 10 | l09 "सीएमएस डॉट आरबीआई डॉट ओआरजी डॉट इन"; browser url "cms.rbi.org.in", sub "RBI Ombudsman"; reel caption | Complaint portal is cms.rbi.org.in | **VERIFIED** | [IOS-FAQ] Q9: *"Online: through the CMS portal at https://cms.rbi.org.in."* post.json slide 7: "Online: cms.rbi.org.in". |
| 11 | l10 "अंकल, आरबीआई कहता है — दस के सारे सिक्के वैलिड हैं!"; caption "RBI KEHTA HAI!" | Restates claim 4 | **VERIFIED** | Same as #4. The line says nothing about a shop being legally bound or punishable, so it is fine. |
| 12 | l11; caption "SIKKA CHALEGA!" | Shopkeeper accepts | Fiction (OK) | It implies nothing about penalties. |
| 13 | Whole script, captions and reel caption | (f) Any implied claim that a shop's refusal is illegal or punishable | **None found (OK)** | No line says a shop *must* accept or that refusing is an offence. That restraint is correct: [FAQ-CUR] mentions no penalty and states *"anyone cannot be forced to accept coins beyond the limits mentioned above"*. Only exception: the ambiguity in #8, fixed below. |
| 14 | Counter sign "SHARMA KIRANA"; cover tag "₹10 COIN ALERT"; cover "EP 3" | Labels | OK (not legal claims) | "EP 3" is not a legal claim, but check that it matches your episode numbering (id is 075). |
| 15 | Reel caption: "Har dukaan pe ek Sharma ji hota hai 😏" | Humorous generalisation | OK (not a legal claim) | — |
| 16 | Reel caption source line: "Coinage Act 2011 Sec 6 · RBI FAQs on Indian Currency · RBI Master Direction on Exchange of Notes and Coins" | Source attribution | OK | All three are real and support the claims. Optional: add "RB-IOS 2026" for the Ombudsman claim. |
| 17 | l12 "AdalatIQ डॉट कॉम। फ्री, किसी भी भाषा में।"; endcard | "Free, in any language" | **UNSUPPORTED** by the fact base (brand claim, not a legal one) | post.json only supports "Ask AdalatIQ free → adalatiq.com". It says nothing about "any language". This is a product claim the owner must confirm. It is outside legal fact-checking and does not block. |
| 18 | Reel caption disclaimer, "Voice: elevenlabs.io" | Disclosure | OK | — |

## Hindi / voice check

- **Nyaya's feminine forms:** l04 "समझाती हूँ" is correctly feminine. No other Nyaya line refers to herself (l05–l09 and l12–l13 have no first-person verbs). ✔
- **Naturalness:** the lines read naturally, in conversational Hinglish-flavoured Hindi ("वैलिड", "लीगल टेंडर", "पेमेंट" suit the audience). Sharma ji's and Rahul's lines are natural.
- **Register (nit):** Nyaya switches between *आप* and *तुम* forms. l04 uses "आइए" and l13 opens "आपके साथ…", but l09 says "शिकायत करो" and l13 ends "कमेंट में बताओ". This mix is common on social media but slightly inconsistent within l13. Optional: "कमेंट में बताइए!" and "शिकायत कीजिए". Not required.
- l08 "बैंक, सिक्के लेने से…": the comma is only a TTS pause. OK.

## Required fixes

1. **l09: give the refusal a clear subject, the bank, so it can't be heard as the shopkeeper.**
   - Current: `[helpful] मना करे, तो पहले बैंक में शिकायत करो। तीस दिन में जवाब न मिले, तो आरबीआई लोकपाल — सीएमएस डॉट आरबीआई डॉट ओआरजी डॉट इन।`
   - Change to: `[helpful] बैंक मना करे, तो पहले बैंक में शिकायत करो। तीस दिन में जवाब न मिले, तो आरबीआई लोकपाल — सीएमएस डॉट आरबीआई डॉट ओआरजी डॉट इन।`
   - (The l09 word cues "तीस दिन" and "आरबीआई लोकपाल" are unchanged, so the timings still match.)

### Recommendations (not blocking)

- **R1:** In l09, consider "आरबीआई ओम्बड्समैन" instead of "आरबीआई लोकपाल". That is the term in RBI's current Hindi FAQ [IOS-FAQ-HI], and it avoids confusion with the anti-corruption Lokpal. If you change it, update the `browser` and `caption` cue words from "आरबीआई लोकपाल" to match.
- **R2:** l12 "किसी भी भाषा में": the AdalatIQ owner should confirm this product claim.
- **R3:** l13 "कमेंट में बताइए!" for consistent आप register.
- **R4:** Check that "EP 3" on the cover is the intended episode number.

OVERALL: FAIL

## Fixes applied (by the drafter, after this report)
- l09: now "बैंक मना करे, तो पहले बैंक में शिकायत करो। …" exactly as required above.
- l09: "आरबीआई लोकपाल" → "आरबीआई ओम्बड्समैन" (RBI's Hindi FAQ term), per the optional note.
- l13: "बताओ" → "बताइए" (polite form), per the optional note.
- On-screen step 1 caption now reads "1. BANK NE MANA KIYA? SHIKAYAT" to match l09.
- "किसी भी भाषा में" (any language) is the owner's own description of AdalatIQ.
No other wording changed. Status set to verified.

## Later edit (owner request)
- Narrator changed from Nyaya (female) to a male voice-over: l04 "समझाती हूँ" → "समझाता हूँ". No factual wording changed.
