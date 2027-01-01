# Fact-check: 140-newyear-numbers (New Year reel + caption), 1 Jan 2027

I checked this independently and did not draft the script. I checked every `lines[].text` (ignoring the [tags]), all on-screen beat text (captions, bignums, endcard), the cover, and `reel_caption.txt`.

Basis:
- 070 stalking: `published/2026-12-06-1830-070-stalking-en/post.json`, `story/episodes/070-stalking/factcheck.md`, and `reports/week-2026-11-30.md`.
  - PIB-2239605 (WCD, 13 Mar 2026): "Emergency Response Support System (ERSS-112) has been established in all 36 States and UTs"; "a fully functional dedicated Women Helpline (WHL-181) is operational in 35 States and UTs except West Bengal".
  - PIB WCD, 18 Dec 2024: National Cyber Crime Reporting Portal and helpline 1930.
- 076: post.json lists "National Consumer Helpline: 1915 (8 am–8 pm)" and "WhatsApp: 8800001915".
- 077: the post says to block **promotional** calls and SMS through 1909 or DND. The 077 fact-check keeps this separate from unregistered or fraud spam, which DND does not block; you can only complain about those. Post slide 7 says: "If you've already lost money, report it immediately to the cyber-crime helpline 1930 or at cybercrime.gov.in."
- Extra official check: the basis does not say what 112 covers, so I looked it up. PIB (MHA), 28 Nov 2018, PRID 1554117, says ERSS 112 is "integrated with Police (100), Fire (101), Health (108) and Women helpline (1090) Services". This supports "police, fire, ambulance" and the "MHA" in the Source line. I also saw PIB WCD, 30 Dec 2026, PRID 2356924. It still describes WHL-181 as a 24-hour toll-free helpline and says nothing that contradicts the West Bengal exception.

| # | Item | Verdict | Reason | Exact replacement (FIX only) |
|---|---|---|---|---|
| 1 | l01 "नया साल शुरू! पर क्या आपके फ़ोन में ये पाँच नंबर सेव हैं?" + captions "NAYA SAAL 2027!", "YE 5 NUMBERS SAVE HAIN?" | PASS | Hook only. Natural Hindi. | — |
| 2 | l02 Rahul "कौन से नंबर? बताओ, अभी सेव करता हूँ!" + "ABHI SAVE KARTA HOON!" | PASS | Natural. | — |
| 3 | l03 "पहला — एक-एक-दो। पुलिस, फ़ायर, एम्बुलेंस — किसी भी इमरजेंसी में।" + bignum 112, "EMERGENCY", "POLICE · FIRE · AMBULANCE" | PASS | ERSS-112 covers all 36 States/UTs (PIB-2239605), and PIB-1554117 confirms it is integrated with police, fire and health (108). | — |
| 4 | l04 "दूसरा — उन्नीस सौ तीस। साइबर फ़्रॉड में पैसे गए? तुरंत कॉल करो।" + bignum 1930, "CYBER FRAUD", "PAISE GAYE? TURANT CALL" | PASS | Matches 077 slide 7 ("lost money … report immediately … 1930") and 070. Limiting it to "पैसे गए" is correct and does not overstate. | — |
| 5 | l05 "तीसरा — उन्नीस सौ पंद्रह। नेशनल कंज़्यूमर हेल्पलाइन — ख़रीदारी या सर्विस की शिकायत के लिए।" + bignum 1915, "CONSUMER HELPLINE", "KHAREEDARI / SERVICE SHIKAYAT" | PASS | Fair. NCH takes consumer complaints, and under the CPA a consumer is someone who buys goods or takes a service. It does not promise a result. Optional: the hours (8am–8pm) could go in the caption, because 1915 is not 24x7, unlike 112 and 181. | — |
| 6 | l06 "चौथा — उन्नीस सौ नौ। प्रमोशनल स्पैम कॉल्स और SMS ब्लॉक करने के लिए।" | FIX | "प्रमोशनल स्पैम" blurs two things. DND through 1909 blocks **promotional** calls and SMS. It does not block unregistered or fraud spam (077 fact-check). Dropping "स्पैम" fixes this. | `[clear, punchy] चौथा — उन्नीस सौ नौ। प्रमोशनल कॉल्स और SMS ब्लॉक करने के लिए।` (cue words "उन्नीस सौ नौ" and "प्रमोशनल" kept) |
| 7 | l06 beat navy caption "SPAM CALLS / SMS BLOCK" | FIX | Overstates: it reads as "blocks all spam". Use the wording already approved in 077. | `PROMO CALLS + SMS BLOCK` (cue "उन्नीस सौ नौ" unchanged) |
| 8 | l06 beat gold caption "PROMOTIONAL CALLS (DND)" + bignum 1909 | PASS | Accurate. Leaving out SMS here is fine because the navy caption covers it. | — |
| 9 | l07 "और पाँचवाँ — एक-आठ-एक। महिला हेल्पलाइन — बस पश्चिम बंगाल में ये नंबर नहीं है।" + bignum 181, "WOMEN HELPLINE", "WEST BENGAL MEIN NAHI" | PASS | PIB-2239605: operational in 35 States/UTs except West Bengal. Optional for smoother Hindi: "बस पश्चिम बंगाल में ये हेल्पलाइन नहीं चलती।" (cue "पश्चिम" kept). | — |
| 10 | l08 Priya "ये रील अपने घरवालों को भेजो — उनके फ़ोन में भी ये नंबर होने चाहिए!" + "GHARWALON KO BHEJO!" | PASS | Natural. | — |
| 11 | l09 Sharma "सबको नए साल की बहुत-बहुत शुभकामनाएँ!" + "SHUBHKAAMNAYEIN!" | PASS | — | — |
| 12 | l10 "AdalatIQ की तरफ़ से — हैप्पी न्यू ईयर! अपने हक़ जानिए — AdalatIQ डॉट कॉम।" + endcard "Happy New Year 2027!", "SHARE KARO!", "Family group mein bhejo" | PASS | Brand CTA, no legal claim. | — |
| 13 | Cover "NEW YEAR SPECIAL", "2027 MEIN YE", "5 NUMBERS SAVE KARO" | PASS | — | — |
| 14 | Caption hook and share/greeting lines | PASS | — | — |
| 15 | Caption "112 · Emergency: police, fire, ambulance" | PASS | As #3. | — |
| 16 | Caption "1930 · Cyber fraud mein paise gaye? Turant call karo (cybercrime.gov.in)" | PASS | Correct. Optional for clarity: "Turant 1930 par call karo ya cybercrime.gov.in par report karo". | — |
| 17 | Caption "1915 · National Consumer Helpline: khareedari ya service ki shikayat (WhatsApp 8800001915)" | PASS | Matches the 076 post. Optional: add "8am–8pm". | — |
| 18 | Caption "1909 · Promotional spam calls aur SMS block karo (DND)" | FIX | Same as #6. | `1909 · Promotional calls aur SMS block karo (DND)` |
| 19 | Caption "181 · Women Helpline (West Bengal mein nahi)" | PASS | PIB-2239605; same wording as the 070 post. | — |
| 20 | Caption "Source: PIB (MHA, WCD Ministry, TRAI, DoT) · National Consumer Helpline · TRAI TCCCPR 2018" | PASS | Fair. MHA: PIB-1554117 (112). WCD: PIB-2239605 and 18 Dec 2024 (112, 181, 1930). TRAI and DoT (Communications): the 077 PIB sources (1909, 1930). NCH: 1915. TCCCPR 2018 is the DND regulation, which 077 cites "as amended 2025 and 2026". That is acceptable shorthand. | — |
| 21 | Caption disclaimer, follow line, CTA, hashtags | PASS | House format. (Nit: #UPSC #Exam #Job are off-topic, but this is not a fact issue.) | — |

## Required fixes
1. l06 voice → `[clear, punchy] चौथा — उन्नीस सौ नौ। प्रमोशनल कॉल्स और SMS ब्लॉक करने के लिए।`
2. l06 beat navy caption `SPAM CALLS / SMS BLOCK` → `PROMO CALLS + SMS BLOCK`
3. Reel caption line → `1909 · Promotional calls aur SMS block karo (DND)`

All beat cue words ("उन्नीस सौ नौ", "प्रमोशनल") are still in the new l06 line, so no cue changes are needed.

OVERALL: FAIL

## Resolution (drafter, 2027-01-01)
All 3 required fixes applied, plus the optional wording. Script marked verified.
