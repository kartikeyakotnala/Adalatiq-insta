# Fact-check: 077-spam-calls (story reel + caption), 27 Dec 2026

Basis: queue/2026-12-10-0930-077-spam-calls-en/post.json (verified carousel) and its fact-check in reports/week-2026-12-07.md. Cross-checked against TRAI PR 11/2025 (https://cms.trai.gov.in/sites/default/files/2025-02/PR_No.11of2025.pdf) and TRAI PR 119/2026 (https://www.trai.gov.in/sites/default/files/2026-09/PR_No119of2026.pdf).

Key source points:
- The 15-day bar, one-year disconnection and blacklisting apply to a **sender found violating**. They are not triggered by every complaint. PR 11/2025 set the threshold at 5 complaints in 10 days. PR 119/2026 changed it to 3+ unique complaints in 10 days plus an AI flag.
- Complaining without a DND preference applies to spam from **unregistered senders** only (PR 11/2025; post slide 4).
- 140 numbers are for registered promotional calls. If a customer has **not** set DND, a promotional call from a 140 number does not break the DND rules.

| # | Item | Verdict | Reason | Replacement (exact) |
|---|---|---|---|---|
| l01 | राहुल का फ़ोन — फिर से बजा! … दसवीं कॉल | PASS | Story setup. Natural Hindi. | — |
| l02 | Telecaller: pre-approved loan, credit card, lucky draw | PASS | Illustrative pitch, as in the post hook. | — |
| l03 | भाई, मुझे कुछ नहीं चाहिए! … | PASS | — | — |
| l04 | 1909 पर कॉल या SMS, या TRAI DND ऐप — प्रमोशनल कॉल्स और SMS ब्लॉक | PASS | Matches slide 1: promotional calls **and** SMS. Leaving out sector choice and the operator app is a fine simplification. | — |
| l05 (a) | फिर भी आएँ? सात दिन के अंदर शिकायत — उसी ऐप पर, या 1909 पर | PASS | Slide 3: 7 days. Channels include the DND app and 1909. | — |
| l05 (b) | बिना रजिस्ट्रेशन वाले स्पैमर की शिकायत, DND लिए बिना भी | PASS | Correctly limited to unregistered senders (slide 4). Plain and natural. | — |
| l06 | स्पैमर पर कार्रवाई भी होती है — पहली बार में 15 दिन आउटगोइंग बंद, दोबारा… एक साल कनेक्शन कट | FIX | The numbers are right. Coming straight after "शिकायत करो", though, it sounds as if your complaint gets the caller barred. In fact the action follows a **violation that is found**, after a complaint threshold. A small wording change fixes this. | `स्पैमर पकड़ा जाए, तो कार्रवाई होती है — पहली बार में पंद्रह दिन के लिए आउटगोइंग बंद, और दोबारा किया, तो एक साल के लिए कनेक्शन कट!` (cue words पंद्रह and एक साल are kept) |
| l07 | कॉल फ़्रॉड लगे — जैसे KYC — संचार साथी के चक्षु पर रिपोर्ट; पैसे गए तो 1930 | PASS | Slides 6–7: Chakshu (on Sanchar Saathi) is for suspected fraud such as fake KYC. 1930 is for money already lost. | — |
| l08 | उन्नीस सौ नौ — सेव कर लिया! | PASS | Harmless. | — |
| l09 | AdalatIQ डॉट कॉम। फ्री, किसी भी भाषा में। | PASS | Brand CTA, not a legal claim. | — |
| l10 | फ़ॉलो करो — अगला एपिसोड जल्द। | PASS | — | — |
| beat1 phone notif sender "+91 140XXXXXXX" | Phone screen | FIX | The format is fine (140 + 7 digits = 10 digits). The problem is what it says. A 140 number is a **registered** promotional line, and Rahul has no DND yet. So this call is lawful, and the reel then calls this caller a spammer and shows them in the l06 penalty scene. That is unfair. Use an ordinary mobile number so the caller is an unregistered spammer. That fits l05(b) and l06. The 140 series still appears in the caption tip. | `+91 98XXXXXXXX` |
| beat1 captions "PHIR SE CALL!", "AAJ KI 10VI!" | On-screen | PASS | — | — |
| beat2 "PRE-APPROVED LOAN!", "CREDIT CARD!", "LUCKY DRAW!" | On-screen | PASS | — | — |
| beat3 "KUCH NAHI CHAHIYE!", "BAND KAISE HONGI?" | On-screen | PASS | — | — |
| beat4 rule "BLOCK KARO / 1909 YA TRAI DND APP", bignum 1909, "CALL YA SMS KARO", "PROMO CALLS + SMS BLOCK" | On-screen | PASS | Matches slide 1. | — |
| beat5 rule "PHIR BHI AAYE? / 7 DIN MEIN SHIKAYAT", "7 DIN", "APP YA 1909 PAR" | On-screen | PASS | — | — |
| beat5 "DND NAHI LIYA? PHIR BHI SHIKAYAT" | On-screen | FIX | It leaves out the "unregistered sender" limit, so it reads as "you can complain about any promotional call without DND". That is wrong for 140-series promotional calls. | `UNREGISTERED SPAMMER? BINA DND BHI SHIKAYAT` (cue word बिना unchanged) |
| beat6 "SPAMMER PAR ACTION", "PEHLI BAAR: 15 DIN OUTGOING BAND", "DOBARA: 1 SAAL CONNECTION CUT!" | On-screen | PASS | Matches slide 5. With the l06 voice fix and the phone-number fix, the scammer character is an unregistered spammer, so the label is fair. | — |
| beat7 "FRAUD CALL? (KYC WAGERAH)", browser sancharsaathi.gov.in / "Chakshu: fraud call/SMS report karo", "PAISE GAYE? TURANT 1930" | On-screen | PASS | Slides 6–7. | — |
| beat8 "1909 SAVE KARO!" | On-screen | PASS | — | — |
| endcard ask/cta/share | On-screen | PASS | — | — |
| cover tag/title "SPAM SE PARESHAN?", "LOAN CHAHIYE SIR?" | Cover | PASS | — | — |
| Caption hook + series line | Caption | PASS | — | — |
| Caption ✅1 Block karo… | Caption | FIX | Doesn't say that DND blocks **promotional** calls/SMS only. Leaves out the operator website. | `✅ Promotional calls/SMS block karo: 1909 par call ya SMS karo, ya TRAI DND app / apne operator ka app ya website use karo` |
| Caption ✅2 7 din, DND app/operator app/website/1909 | Caption | PASS | Slide 3. | — |
| Caption ✅3 Bina registration wale spammer… | Caption | PASS | Slide 4. | — |
| Caption ✅4 15 din / 1 saal / blacklist | Caption | PASS | Slide 5. Says "ho sakte hain" for blacklisting. | — |
| Caption ✅5 Chakshu on Sanchar Saathi app / sancharsaathi.gov.in (KYC, investment) | Caption | PASS | Slide 6. | — |
| Caption ✅6 1930 / cybercrime.gov.in | Caption | PASS | Slide 7. | — |
| Caption Tip 140/1600 | Caption | FIX | "number promotional calls hote hain" is awkward Hindi. For 1600 it leaves out financial services and transactional calls (slide 2). | `Tip: 140… se shuru hone wale number promotional calls ke liye hain, aur 1600… wale bank, finance aur insurance companies ki service/transactional calls ke liye.` |
| Caption tag line, Source, disclaimer, follow/CTA, hashtags | Caption | PASS | Source matches the post. Disclaimer is present. | — |

## Required fixes
1. l06 voice → `स्पैमर पकड़ा जाए, तो कार्रवाई होती है — पहली बार में पंद्रह दिन के लिए आउटगोइंग बंद, और दोबारा किया, तो एक साल के लिए कनेक्शन कट!`
2. beat1 phone notif sender → `+91 98XXXXXXXX`
3. beat5 caption → `UNREGISTERED SPAMMER? BINA DND BHI SHIKAYAT`
4. Caption ✅1 → `✅ Promotional calls/SMS block karo: 1909 par call ya SMS karo, ya TRAI DND app / apne operator ka app ya website use karo`
5. Caption Tip → `Tip: 140… se shuru hone wale number promotional calls ke liye hain, aur 1600… wale bank, finance aur insurance companies ki service/transactional calls ke liye.`

OVERALL: FAIL

## Resolution (drafter, 2026-12-27)
All 5 required fixes applied verbatim. Script marked verified.
