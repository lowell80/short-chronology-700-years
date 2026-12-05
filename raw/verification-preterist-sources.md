# Scratch: Verification pass — primary sources cited by the two repos (2026-12-05)

Goal: before the dossier cites anything derived from `dan3-website` / `The-Preterist-Perspective`, verify the primary sources those repos quote, and get citable public-domain texts.

Local copies (this folder, gitignored): `tacitus-histories.txt` (Gutenberg 16927, Cook 1907), `josephus-1792-v6` (archive.org `bim_..._1792_6`), `josephus-wj-vol4.txt` (archive.org `wholegenuinework04jose`, degraded OCR), `eusebius-spck.txt` (archive.org `SPCKEusebius1`, 1927 ed.), `eusebius-1843.txt` (archive.org `greekecclesiasti04lond`, no Pella hit), `clarke-ad70.txt`.

## Verdict table

| Claim (as quoted on The-Preterist-Perspective / dan3) | Verdict | Evidence |
|---|---|---|
| **Eusebius, HE 3.5** — the disciples "departed to Pella" before the war by divine revelation | ✅ **Verified** | SPCK 1927 ed. (archive.org `SPCKEusebius1`), HE 3.5: "the people of the church at Jerusalem, in accordance with a certain oracle that was vouchsafed by way of revelation to approved men there, had been commanded to depart from the city before the war, and to inhabit a certain city of Percea. They called it Pella. And when those who believed in Christ had removed from Jerusalem… the Justice of God then visited upon them all their acts of violence to Christ and His apostles." — exactly the preterist use. |
| **Josephus, WJ 5.395** — "It was now a miserable case, and a sight that would justly bring tears into our eyes… the children also, gasping for want of food" | ✅ **Core verified** (numbering caveat) | 1792 Whiston ed. vol 6 (archive.org `bim_..._1792_6`), "THE JEWISH WAR. Book V," §393: "It was now a miserable case, and a fight [OCR: sight] that would justly bring tears into our eyes…" The "bodies of aged men… gasping" line is the standard 1609-translation rendering of the same passage; the 1792 OCR degrades past that point. Modern (Rabbin) numbering puts the "miserable case" sentence at **5.393**, not 5.395 — the repos use the 1609-edition numbering. |
| **Tacitus, H 5.10** — "The Jews fought with the utmost desperation, and the Romans with all their strength" | ✅ **Genuine passage** (wording = 1914-style translation) | Latin: *Iudaei summam desperationem ostendebant, Romanum nomen vim omnem in se iecit* (H 5.10) — real, well-attested line. The 1907 Cook translation (Gutenberg 16927) renders the section differently; the repo's wording matches the Jackson 1914 rendering. |
| **Tacitus, H 5.5** — "sinister and abominable" (of Jewish customs) | ✅ **Substance genuine** (loose paraphrase) | Cook 1907 (Gutenberg 16927), H 5.5: "Their other customs are impious and abominable, and owe their prevalence to their depravity." Latin *atrocitates et abominabiles*. The repo's "sinister and abominable" is a paraphrase, not a quotation. |
| **Tacitus, H 5.10** — "Titus refused the title conqueror" | ⚠️ **Misattributed** | No such statement in H 5.10 (checked the full Cook 1907 Book V). The refusal of the title *victor* belongs to **Suetonius, Vespasian 8.4** (after the Jewish war: the Flavian pair "were not thought to need the title of victor") and **Tacitus H 2.89.4** (after the 69 civil war: Titus would not let the name *victor* be given to Vespasian). The *fact* is real; the *citation* in the repo is wrong. |

## Integration consequences
1. Eusebius HE 3.5 + Josephus WJ 5.39x + Tacitus H 5.5/5.10 can be cited in the dossier **as primary sources** (not as "the repo claims"), with the caveats above.
2. The "conqueror" detail, if used at all, must be cited as **Suetonius Vesp. 8.4**, not Tacitus 5.10.
3. The repos' other claims (Eusebius on "Pella" as the *only* escape, Josephus's famine as *the* fulfillment evidence, etc.) remain at "reports/argues" level — not verified, not integrated.

## Access notes (for reproducibility)
- **Wright 1994 PDF**: his site 404s it; live `kc-cofc.org` Clarke PDF is a JS shell; both recovered from **Wayback Machine** (Wright 2007-snapshot; Clarke 2023-03-26).
- **archive.org**: Google-scan items (`*goog`) return 503/401 for direct file download; DLI (`dli.bengal.*`) and BIM (`bim_*`) items download fine. `wholegenuinework04jose` OCR is too degraded for verbatim work; `bim_*_1792_*` (Whiston 1792) is usable.
- **Eusebius**: earlychurch.freespace.virginia.edu is down (no Wayback snapshot); ccel.org static book pages are gone (JS app). Working source: SPCK 1927 ed. via archive.org.
- **Tacitus**: Gutenberg ebook 16927 (Cook 1907) — clean plain text.
