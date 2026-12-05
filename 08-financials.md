# 08 — Follow the Money: The Financials

> A financial map of the ecosystem documented in this dossier: who sells what, at what price, through which rails, and what the visible numbers do (and do not) imply. All web data accessed **2026-12-05**.
>
> **Evidence standard (two-tier, per the research brief):**
> - **Verified** — a figure read directly from a primary source on 2026-12-05 (a live page, an API payload, a campaign page, a donation record). Tagged inline with a "verified 2026-12-05" annotation (the ✅ mark is used in the `raw/` working files, not in this file).
> - **Estimates** — derived figures. Every estimate shows its inputs and method; they are labeled *estimate* throughout and carry a confidence mark: **[C]** = constrained by ≥2 independent data points; **[W]** = wide, one data point + niche priors. No payment data for any rail is public; nothing in §4.2 is a verified payment amount.
>
> Single-source items are flagged 🟡. Raw working files: [`raw/research_financials_books.md`](raw/research_financials_books.md) and [`raw/research_financials_platforms.md`](raw/research_financials_platforms.md); full source register in [`SOURCE_LOG.md`](SOURCE_LOG.md) §C3. Access failures are logged in both raw files, not hidden.

---

## 0. TL;DR — the key figures

1. **The "3 books" the dossier owner observed are Paul Stobbs' (ucon).** Amazon now lists a 3-book series — *Volume I: The History* (Jul 2024), *Volume II: The Now* (**Aug 28, 2026**), *The Complete Works* (**Dec 1, 2026**) — all KDP self-published, Amazon-only, 4 formats each plus 9 machine-translated Kindle editions. The series grew "1 book" → "3 books" between a 2026-07-24 Wayback snapshot and 2026-12-05. Sales estimate: **~9K–27K copies / ~$130K–380K lifetime revenue on Vol I** (estimate, §2.1.4).
2. **Stobbs is bigger than the 2026-12-04 dossier recorded — and the Dec 5 figures were themselves transposed (corrected in the re-verification, §1.3).** His `UnderstandingConspiracy` channel (UCUrZu…, the Nephilim/book channel) has **128K subs, 902 videos, 11.46M lifetime views** (Data API, 2026-12-05). He runs a second channel, **Understanding Creativity (11K subs, 25 videos, 297,654 views)**, described as "the passion project of Paul Stobbs." His model: content machine → book funnel (the channel description is now *only* the book link).
3. **JT (the ~71K-sub amplifier) has no book** — his stack is AdSense, a supplement sponsor (Modern Roots Life), a 4-tier Patreon, a 441-member paid Telegram group ("Mixtape", price unpublished), a $30 merch catalog, and a 4-tier creator-coaching business (Echoes of Truth Network, prices hidden behind Stripe/Calendly). **Est. $8K–45K/mo, central read ~$15–20K** (estimate, §4.2). A third-party merch vendor identifies him as **"Joe Telford"** 🟡 (matches his own Linktree's `facebook.com/joe.telford`) — the first concrete name candidate for "JT" in the web record.
4. **The most visible rails are the smallest.** Every price in the ecosystem (books, tiers, merch) is public; the two rails likely carrying the most money — the EoT coaching business and the MRL sponsorship — are the only ones with *no* published price.
5. **The legacy lineage is commercially dead.** Heinsohn's store is offline (503), Mantis-Verlag serves "Go Away!", all Fomenko publisher domains are NXDOMAIN, Rohl's *A Test of Time* is out of trade print. Only Velikovsky's titles remain in continuous commercial print — the 75-year-old shelf the 2026 KDP books lean on.
6. **Network-level estimate:** roughly **$20K–60K/mo across the live network, central read ~$25–35K** (estimate; the components sum to a wider $12.5K–71.5K — §4.3).

---

## 1. Scope, method, and corrections

### 1.1 Method

Two parallel web-research passes (2026-12-05): **books/publishing** (Amazon product/author pages, GoFundMe, Wayback, Open Library, per-creator book sweeps) and **platform rails** (Patreon campaign payloads, Telegram preview pages, Shopify/Squarespace/Stripe endpoints, yt-dlp channel metadata, Rumble, TikTok). All figures carry access dates; blocked targets are logged as failures, not gaps filled with guesses. This file corrects and extends the 2026-12-04 creator profiles in `03-creators.md` without restating them.

### 1.2 Corrections to the 2026-12-04 dossier (all verified 2026-12-05)

| # | 2026-12-04 record | 2026-12-05 verified state |
|---|---|---|
| 1 | ucon: "5 videos" on YouTube | **Corrected again 2026-12-05 (re-verification, §1.3): 902 videos, 128K subs, 11.46M total views** (Data API). The "5" / "11K" / "20,585 views" figures were all misreads; the Dec 5 "496 videos" was a yt-dlp subset of the 902. Top video in the 496-video sample: 620K views; median ~8.8K. |
| 2 | ucon: single 11K channel | **Corrected again 2026-12-05 (re-verification, §1.3): the two channels' figures were transposed in the Dec 5 pass.** UnderstandingConspiracy (UCUrZu…) = 128K subs / 902 videos / 11,462,732 views; Understanding Creativity (UCXht…) = 11K subs / 25 videos / 297,654 views. No evidence of any transfer event. |
| 3 | ucon: "no Rumble channel located (404s)" | **`rumble.com/user/UnderstandingConspiracy` is live, 1.68K followers.** |
| 4 | Stobbs: 1 book (*Vol I*, 2024) | **3 books** — Vol II (2026-08-28) + *The Complete Works* (2026-12-01) live (§2.1). |
| 5 | ucon: "Patreon, Telegram, Teespring/PayPal" rails | **None located on any live page** — the Dec 4 list was corpus-derivative (transcript mentions), not independently verified. His verifiable rails: books, YouTube (2 channels), Rumble. |
| 6 | JT TikTok: "200,000+ (Oct 2023, single source)" | **106,300 followers** (verified 2026-12-05) — down ~47% from the 2023 figure. |
| 7 | JT: "pseudonymous — no real name in the web record" | **Name candidate: "Joe Telford"** 🟡 — stated by a third-party merch vendor (shopmmca.com) and consistent with the `facebook.com/joe.telford` link in JT's own Linktree. Single-source on the vendor side; not self-published. |
| 8 | JT: "Members Only" paywalled section on jtfollowsjc.com | **Dead link** — `/members-only/` 404s; the homepage button is `href="#"`. The paywall function now sits in Patreon + the Mixtape group. |
| 9 | JT: sponsor's co-host "Josh Trux" | **"Trux" absent from the public web record.** The MRL founder is `@templemaintenancejosh` ("Josh"); no page or search hit uses the surname "Trux." |
| 10 | Var Valley: active conduit | **Dormant since 2026-05-29** (channel RSS; 887 subs unchanged). The Heinsohn video's views crept 13,021 → 13,028 in one day. |

### 1.3 Re-verification pass (2026-12-05, same day — live re-check of §1.2 and the ledger)

A full live re-check (YouTube Data API + direct fetches; all 200 OK, no blocks — `raw/verification_web_2026-12-05.md`) found **one systematic error and four data errors** in the Dec 4/5 record:

| # | Dec 4/5 record | Re-verified state (2026-12-05) |
|---|---|---|
| R1 | ucon channels: UCon "11K subs / 496 videos / 20,585 views"; UC "128K subs" | **Transposed.** UCUrZu… (UnderstandingConspiracy, the Nephilim/book channel) = **128K subs / 902 videos / 11,462,732 views**; UCXht… (Understanding Creativity) = **11K subs / 25 videos / 297,654 views**. (Data API, both channel IDs; channel descriptions confirm the assignment.) |
| R2 | Ammi rebuttal book "3.0★/274 ratings" | **3.0★ / 4 ratings** (BSR #4,421,923) — the "274" was a copy-paste of Vol I's count. |
| R3 | MRL "96 SKUs, $4.77–$199.77" | **30 products / 159 variants, $0.50–$1,500.00** (`/products.json`). |
| R4 | JT merch "$30.00 / $32.00" | **All 6 products $30.00** (WooCommerce store API); no $32 product exists. `/members-only/` 404 confirmed. |
| R5 | Complete Works "4.3★" | **No star rating / no count on the live page** (4 days old). |

Also re-confirmed unchanged (2026-12-05): GoFundMe £12,758/177; JT 71K subs / 637 videos / 8,100,090 views; TikTok 106,300; t.me 974 / 441; Rumble 3,861 / 1,685; Patreon tiers $0/$5/$25/$50 (+$48/$240/$480 yr); Vol I 4.7★/274; Vol II 4.6★/16; MMCA hat $30.99 + "Joe Telford" copy. Amazon BSRs are daily-volatile (Dec 5 re-read: Vol I #312,484; Vol II #128,296; CW #272,666 — the §2.1.1/§4.1 table keeps the 2026-12-05 morning snapshot).

---

### 2.1 The lead, resolved: Paul Stobbs' 3-book series

**Whose 3 books?** The 2026 Aug–Dec pair is **Paul Stobbs'**, not JT's. Verification trail: a Wayback snapshot of the Vol I product page (2026-07-24) shows the series as "Nephilim Looked Like Clowns (**1 books**)"; live Amazon data (2026-12-05) shows "**3 books**" on all three titles. JT was checked thoroughly and has **no book** (his Amazon presence is a *podcast*; his site is merch-only — §2.1.5).

#### 2.1.1 The series (verified 2026-12-05, Amazon.com)

| | **Vol I: The History** | **Vol II: The Now** | **The Complete Works** |
|---|---|---|---|
| Published | 2024-07-02 | **2026-08-28** | **2026-12-01** |
| ISBN-13 | 979-8328821551 | 9798192574928 | 9798166555052 |
| Main ASIN | B0D8FPB89G (HC) | B0HF8GPXR7 (PB) | B0HS1DP8ST (PB) |
| Other formats | PB B0D8GYGWGD · K B0DC5S5TLR · Aud B0FJBLNW3F | HC B0HF8TPLCT · K B0HF8PLVWQ · Aud B0HNTMMMWK | HC B0HS1L226W · K B0HS1D34S1 · Aud B0HSK5RZWT |
| Price (US) | HC $39.99 · PB $29.18 (from $27.99 AOD) · K $9.99 · Aud $21.32 | PB $29.99 · HC $39.99 · K $12.99 · Aud $17.49 | PB $39.99 · HC $49.99 · K $12.99 · Aud $30.59 |
| Extent | 321 pp | — | 516 pp (≈ Vols I+II combined) |
| Ratings | **4.7★ / 274** | 4.6★ / 16 | (no rating yet, 4 days old) |
| BSR (Books) | #281,260 (was **#695,445** on 2026-07-24) | #116,679 | #247,529 |
| Niche rank | #8 Demonology & Satanism | #55 Religious Arts & Photography | #171 History of Civilization & Culture |
| Publisher | Independently published (KDP) | same | same |

All in stock, Amazon.com (US marketplace) only. **Foreign editions:** 9 KDP auto-translated Kindle editions (German, Italian, French, Portuguese, Spanish; Vol II only in Spanish) at $9.99–12.99 🟡 (KDP machine-translation feature; the first sign of international reach for a UK author with a tiny base audience — per-language sales almost certainly single/low-double digits, estimate).

#### 2.1.2 The funnel (current state)

- The channel's "Get The Book Here!" link (`shorturl.at/7HKtA`) **still resolves to Vol I only** — it has not been re-aimed at Vol II or the Complete Works. Discovery of the 2026 books runs through Amazon's series shelf and algorithmic cross-sell, not the funnel link.
- No own-site sales: Stobbs has no store; Amazon is the only visible channel.
- The 46-episode *Nephilim Looked Like Clowns* YouTube series, the 496-video upload machine, and constant guest appearances on other channels' podcasts are the top-of-funnel; the description's single link is the exit.

#### 2.1.3 Crowdfunding — the one hard pre-publication dollar figure

The 2023 GoFundMe (`gofundme.com/f/the-nephilim-looked-like-clowns-book-project`, re-verified live 2026-12-05) is **unchanged: £12,758 from 177 donations** (goal £15,000; opened 2023-04-04; ≈$16.5K at ~1.30 FX, estimate). **No second crowdfunding round exists** for the 2026 volumes (GoFundMe sweep + search-index check, 2026-12-05) — Vol II and the Complete Works were self-funded, which is rational at KDP's ~zero marginal cost once the pipeline exists. The 177-donor base is also the seed customer list: 274 ratings on Vol I implies a substantial fraction of the crowdfunding community bought (and rated).

#### 2.1.4 Sales / revenue estimates (all figures are estimates)

Method (stated in `raw/research_financials_books.md` §8): KDP niche nonfiction earns ~1–3% Amazon ratings (industry rule-of-thumb, no hard public data); BSR band → daily-velocity proxy; blended KDP royalty ~$14/unit (Stobbs), ~$20/unit (Vitaliy).

| Book | Verified inputs | Sales (est.) | Revenue (est.) |
|---|---|---|---|
| **Vol I** (2.4 yrs) | 274 ratings; BSR #281,260 (was #695,445 in Jul 2026 — a ~414K-position improvement in 5 months, corroborating a demand lift from the new volumes) | ~9,000–27,000 copies (central ~15K) [W] | **~$130K–380K lifetime** (central ~$210K) [W] |
| **Vol II** (3.5 mos) | 16 ratings; BSR #116,679 | ~500–1,600 (central ~800) [W] | ~$7K–22K [W] |
| **Complete Works** (4 days) | 0 ratings; BSR #247,529 | ~5–20 so far; first-month run-rate ~15–45 copies [W] | ~$200–600/mo potential [W] — the $39.99–49.99 compendium may become the series' anchor product |
| **Vitaliy, *Soul In The Belly*** (2 yrs) | 22 ratings; BSR #1,070,109 | ~700–2,200 (central ~1,100) [W] | ~$14K–44K [W] |

Sanity check: 15K copies over 2.4 years from a **128K-sub channel + an 11K-sub second channel** (re-verified 2026-12-05, §1.3 R1 — the two channels' figures were transposed in the Dec 5 pass) + Rumble + a 177-donor crowdfunding base is plausible for a super-niche with a repeat-buyer market (4.7★). The BSR trajectory is the strongest independent corroborator in the file.

#### 2.1.5 JT — no book (negative result, checked thoroughly)

jtfollowsjc.com (home, /watch, /about, /events) is merch-only; the YouTube about-links contain no book; Amazon "JT Follows JC" surfaces only a **podcast** (Amazon.de/.in ASINs ~Jan 2023; Audible "Revelations Podcast", episode dated 2026-11-19). Amazon author-name variants ("JT Follows JC", "Follows JC", "J. T. Follows JC") return no books in any accessible index (Amazon search bot-blocked — logged). **JT's monetization contains no book rail as of 2026-12-05.**

### 2.2 Other books in the network

| Author | Book | Verified data (2026-12-05) |
|---|---|---|
| **Vitaliy** (AlphaTalkz, 42.1K subs) | *Soul In The Belly* | Independently published, 2024-12-16; ISBN 9798303844964; ASIN B0DQLFJCF8; PB **$26.00**; 4.4★/22; BSR #1,070,109 / #89,067 Health & Diet. Health/wellness title, not chronology. His "My Book" link is an **Amazon affiliate** link (tag `vitaliypodgor-20`) — a second, small rail. |
| **JasonJack** (35.4K subs) | *In Spirit and Truth: A Seeker's Path to Jesus Christ* | Existence verified from his own channel description (covered chapter-by-chapter in his videos). Publisher/ISBN/date/price **unverified** (Amazon + Google Books blocked). 🟡 |
| All others (Berman, Var Valley, TuneThyHeart, MudFlood, Bennis/Demon Erasers) | — | **No books found.** demonerasers.com is a Replit placeholder; bennisthemenace.com is an unrelated Shopify store; the MudFlood/Tartaria books visible on Amazon (*Tesla & The Cabbage Patch Kids*, *Life Before The Flood*) are genre-adjacent, not by network members. |

**Ecosystem total: 5 English books by 3 network members** (Stobbs ×3, Vitaliy ×1, JasonJack ×1) — plus one third-party *rebuttal* book: *"Did the Nephilim Look Like Clowns?: A Review of Paul Stobbs' Theory"* by **Ken Ammi** (ASIN **B0F23ST1FX**, $20.00, 3.0★/**4 ratings** — re-verified 2026-12-05, §1.3 R2; the earlier "274" was a copy-paste of Vol I's count; author identified 2026-12-05 via his truefreethinker.com article of the same subject, 2024-01-13 — see `raw/research_quote_mash_together.md`). A dedicated counter-publication is itself a market signal: the niche is large enough to sustain a book *against* it. Ammi's Amazon description carries a pull-quote from Stobbs — "…I just kind of mashed stuff together…" — the theory's best self-reported provenance statement (a hypnagogic "vision" → a "clowns, Nephilim, DMT" Google search → an ad-hoc composite). **Verification (2026-12-05): the verbatim phrase is absent from every surviving candidate source** — Nephilim Ep 1 (xd8FjqszXqk, 2016-10-03; the vision story *is* there, ~2:36–4:44), the Dec 2024 JT×ucon livestream (guoXMbBYwZw) — and its most probable source, the Glink Think interview (lFGrYtRKWQA), **has been deleted from YouTube** (Data API-confirmed). The quote survives only in Ammi's own 2024-01-13 article, which quotes it without citing the specific video. See `raw/research_quote_mash_together.md`.

### 2.3 The legacy lineage — commercial status today (brief)

| Figure | Publishing status (2026-12-05) | Commercial significance today |
|---|---|---|
| **Gunnar Heinsohn** | His store `heinsohn-gunnar.eu` is **down (503 Maintenance)**; `mantis-verlag.de` serves "Go Away!" (dead). Last live Wayback snapshot 2026-06-13. Books circulate via second-hand markets and the Q-Mag fan ecosystem. | **Negligible** — small-press German niche titles; his influence is textual (the 2011 presentation + 2013 book), not commercial. |
| **Alex Fomenko** | All publisher domains **NXDOMAIN** (newchronology-press.com, newchronologypress.com, new-chronology.org, fomenko.org); glavred.ru a placeholder. No Open Library catalogue record. | **Near zero** in the West — the 7-volume series survives as a second-hand reference object. |
| **David Rohl** | *A Test of Time* (1995, Bloomsbury/Leo Cooper): out of trade print; library-lendable ebook only. | **Residual** — a 1995 academic-popular book with a cult following; no active publishing program. |
| **Immanuel Velikovsky** | *Worlds in Collision* (1950; reissued through 2009) and *Ages in Chaos* (1952; reissued through 2018) remain in **continuous commercial print** (Prometheus Books). | **The commercial backbone of the genre** — 75-year-old titles with steady trade sales and canonical status; every book in the 2026 KDP stack leans on this shelf. |

The pattern: the *legacy* is textual capital (free, second-hand, public-domain-adjacent); the *commerce* has migrated entirely to the KDP self-publishing side.

---

## 3. The platforms (the rails)

### 3.1 JT_FOLLOWS_JC (@jtfollowsjc) — the economic center of gravity

**Identity note 🟡:** the first concrete name candidate for "JT" is now in the record — the third-party merch vendor **shopmmca.com** (Mann Made Christian Apparel) sells a "JT Follows JC Hat" ($30.99, verified) with product copy: *"Inspired by Truth content creator **Joe Telford**, JT Follows JC logo is available for customization… You can find Joe Telford's content on all platforms at @JTfollowsJC."* This matches the `facebook.com/joe.telford` link in **JT's own Linktree** (verified). Vendor-sourced, single-source on the naming itself — the dossier records it as a name *candidate*, not a confirmed identity.

Verified rail state (2026-12-05):

| Rail | Verified state |
|---|---|
| YouTube | 71K subs; 361 long-form videos (yt-dlp; the Dec 4 "637" included Shorts); recent median **10,000 views/video** (mean 25,097; max 407,000 on a Short) |
| Patreon (live since 2025-03-05) | 4 tiers: **$0 / $5 / $25 / $50** monthly (the $5 tier shows a $48/yr option); top tier includes a T-shirt. **Member count not public** (platform-wide limitation). |
| Telegram | public channel `t.me/jtfollowjc` = **974 subscribers**; premium group `t.me/jtsmixtape` ("JT's Mix Tape") = **441 members**, 22 online. **Price not published anywhere fetchable** 🟡 (premium status is corpus-verified; price is not web-verified). |
| Merch (jtfollowsjc.com, Shopify) | "Jesus Said There Would Be Haters" shirts/tanks **$30.00** (all 6 products — re-verified 2026-12-05, §1.3 R4); Flexfit hats **$30.00** (2 designs). "Members Only" = dead link (§1.2 #8). |
| Merch (shopmmca.com, third party) | JT hat **$30.99** (JSON-LD verified) |
| EoT coaching | 4 tiers; 3 paid purchase endpoints exposed (2× Stripe, 1× Calendly discovery call); **prices hidden**; no Wayback snapshots of the domain exist |
| MRL sponsorship | **30-product Shopify store (159 variants, $0.50–$1,500.00** — re-verified 2026-12-05, §1.3 R3); JT's descriptions use tracked `?bg_ref=` affiliate links; a `/jtfollowsjc` funnel URL exists (resolves to the standard homepage); "Subscriber Squad" subscription-box page exists but is Cloudflare-gated (price unknown) |
| Rumble | `rumble.com/user/jtfollowsjc` — **3.86K followers** (verified; video list JS-gated) |
| TikTok | **106,300 followers** (verified; down from 200K+ in Oct 2023) |
| Instagram / X | present; counts not extractable (JS wall — logged, not estimated) |

### 3.2 Paul Stobbs (ucon) — the "author" with a bigger platform than the dossier knew

**Revised scale (all verified 2026-12-05):**

| Property | UnderstandingConspiracy (UCUrZu…) | Understanding Creativity (UCXht…) |
|---|---|---|
| Subs | **128K** (re-verified 2026-12-05, §1.3 R1) | **11K** |
| Videos | **902** (Data API; the Dec 5 "496" was a yt-dlp subset; the "5" of Dec 4 a misread) | **25** |
| Views | **11,462,732 lifetime** (the Dec 4 "20,585" was a misread); top video **620K** and median **~8.8K** within the 496-video sample; recent range 9K–95K | **297,654 lifetime**; recent uploads low (median ~1.6K) |
| Content | Nephilim/clown 46-episode series; timeline/psyop content; dozens of cross-channel podcast appearances; channel description = the book link only | "Critiques of modern art, explorations of high standards and occult symbolism within classic artwork, community artwork, collaborations" — the art/occult-symbology side of the same audience |

The Dec 4 dossier's "tiny 11K channel, 5 videos" picture understated Stobbs by roughly an order of magnitude on *both* subscribers and content volume. The 2026 picture (re-verified 2026-12-05, §1.3 R1): a **two-channel, ~139K-sub content machine** — 128K/902 on the main channel, 11K/25 on the passion project — whose exit is the book funnel (channel description = the book link only) + Rumble (`rumble.com/user/UnderstandingConspiracy`, **1.68K followers**) + a clips channel (`@UConspiracyClips`, 2.73K subs). **No Patreon, Telegram, Teespring, or PayPal located on any live page** — the Dec 4 list of those rails was corpus-derivative (transcript mentions) and is unconfirmed (§1.2 #5).

### 3.3 Jacob Berman — Var Valley / History Valley

- **Var Valley** (887 subs): dormant since **2026-05-29** (channel RSS). No monetization rail visible. Its role — the Heinsohn conduit — is complete; the audience migrated.
- **History Valley** (54.1K subs, 665 videos, 2–4 uploads/day): Berman's actual operation. **Patreon live since 2021-03-03 with 8 paid tiers: $1 / $5 / $10 / $20 / $30 / $60 / $100 / $300 per month** (verified from the campaign payload) — the most "professional" pricing ladder in the network. Member count not public. Every video description also carries a Discord invite and **sponsored Amazon book links for guests** (an affiliate/endorsement rail; rates not visible). Berman's model is the classic long-form Patreon; his Var Valley "alternative scholars" spin-off was the funnel that fed the JT ecosystem.

### 3.4 Supporting cast (verified 2026-12-05)

| Creator | Subs / scale | Verified monetization |
|---|---|---|
| **Demon Erasers** (Brian "Bennis the Menace"; Ben & Dennis) | 66.5K subs, 225 videos; ~20K views on recent uploads | AdSense only — no Patreon/donation links in sampled descriptions. demonerasers.com is a placeholder. |
| **AlphaTalkz** (Vitaliy) | 42.1K subs; ~1.7K views/video (large base, modest reach) | Patreon live since 2022-01-10: **$3 / $10 / $20** tiers; + the *Soul In The Belly* book + an Amazon affiliate funnel on his book link |
| **JasonJack** | 35.4K subs, 417 videos; ~18.7K views/video | AdSense + self-published book in his channel description (details unverified 🟡) |
| **TuneThyHeart** (Aaron) | 8.44K subs, 85 videos (432Hz "spiritual warfare" audio) | **Direct donations only** (Cash App `$TuneThyHeart`, PayPal `TuneThyHeart@protonmail.com` — both in his channel description); no Patreon. His major rail is his **co-founding share of EoT** (§3.1). |
| **TempleMaintenanceJosh** ("Josh") | 3.81K subs, 143 videos; ~184 views/video | The channel is a **marketing asset**; the business is the **Modern Roots Life store** (30 products / 159 variants, $0.50–$1,500.00; "We do manufacture all of our own supplements" — his description). The channel is the top-of-funnel for the sponsor relationship JT has. |

### 3.5 The two hidden rails

The financial map has two deliberate blind spots, both on JT's side:

1. **Echoes of Truth Network** (coaching for faith-based creators; JV of `TuneThyHeart` + `JTfollowsJC` per the site's own JSON-LD). Four tiers; the three paid tiers' purchase endpoints are exposed (2 Stripe payment links, 1 Calendly discovery call), but **no price is published anywhere**: not in the page HTML, not in the JSON-LD, not in the Stripe checkout shells (JS-only), not in any Wayback snapshot (none exist for the domain), not in third-party search. This is the "high-ticket" rail — the business of selling the *next generation* of creators in this niche the machinery to build their own audience.
2. **Modern Roots Life** (the supplement sponsor). A 30-product Shopify store (159 variants, $0.50–$1,500.00 — re-verified 2026-12-05, §1.3 R3) with a "Subscriber Squad" recurring-box program (page exists; Cloudflare-gated). JT's relationship is sponsorship + tracked affiliate links + shared on-air hosting. **No page states the terms; no page names "Josh Trux"** (the surname is corpus-only — §1.2 #9). The store's revenue and JT's share are not public.

Neither rail's price opacity is unusual in itself (Stripe/Calendly hide pricing by default); what matters analytically is that they are the two rails with the *least* transparency and — given high-ticket coaching norms and a 30-product DTC store — plausibly the *largest* dollars in JT's stack (§4.2).

---

## 4. The money

### 4.1 Verified figures (the hard-dollar ledger)

Everything below was read directly from a primary source on 2026-12-05. Nothing else in this file is a verified payment amount.

| Item | Figure | Source |
|---|---|---|
| Stobbs GoFundMe (2023, closed) | **£12,758 from 177 donations** (goal £15,000) | GoFundMe campaign page |
| Book prices | Vol I: $9.99–39.99 · Vol II: $12.99–39.99 · Complete Works: $12.99–49.99 (4 formats each); 9 foreign Kindle editions $9.99–12.99 | Amazon product pages |
| Vitaliy book price | $26.00 paperback | Amazon product page |
| JT Patreon tiers | $0 / $5 / $25 / $50 per month ($48/yr option on $5 tier) | Patreon campaign payload |
| History Valley Patreon tiers | $1 / $5 / $10 / $20 / $30 / $60 / $100 / $300 per month | Patreon campaign payload |
| AlphaTalkz Patreon tiers | $3 / $10 / $20 per month | Patreon campaign payload |
| JT merch | $30.00 (all products) | jtfollowsjc.com category pages |
| MMCA JT hat | $30.99 | shopmmca.com JSON-LD |
| MRL catalog | **30 products / 159 variants, $0.50–$1,500.00** (re-verified 2026-12-05, §1.3 R3) | modernrootslife.com /products.json |
| Telegram | Mixtape group **441 members** (price unpublished); public channel 974 subs | t.me preview pages |
| Rumble | JT 3.86K followers; Stobbs 1.68K followers | Rumble user pages |
| TikTok | JT 106,300 followers | TikTok embedded data |
| Amazon ratings/BSR | Vol I 4.7★/274 @ #281,260; Vol II 4.6★/16 @ #116,679; CW (no rating, 4 days old) @ #247,529; Vitaliy 4.4★/22 @ #1,070,109 | Amazon product pages |

### 4.2 Revenue estimates (all figures are estimates; inputs verified 2026-12-05)

Conventions: AdSense RPM $1–3 per 1,000 long-form views (mid-to-low CPM niche; US audience skews higher); Shorts $0.05–0.15/1,000; Patreon member assumptions 0.5–2% of engaged audience at the verified blended tier price; [C]/[W] confidence as defined in the header.

| Player / rail | Estimate | Basis (verified inputs) |
|---|---|---|
| **JT — YouTube AdSense** | $300–1,500/mo [C] | median 10K views/video × 8–12 uploads/mo ≈ 100–300K views/mo × $1–3 RPM; a 407K-view Short adds only ~$20–60 |
| **JT — Patreon** | $1,000–6,000/mo [W] | 71K subs + 106K TikTok + 974 TG subs; 150–600 members at $5–50 (blended ~$6–12); member count hidden |
| **JT — Mixtape (Telegram)** | $2,200–4,400/mo [W] | 441 verified members × $5–10/mo (price unpublished 🟡) |
| **JT — merch (own + MMCA)** | $650–3,600/mo [W] | $30.00 AOV (verified — all products $30, §1.3 R4); 20–100 orders/mo for a 71K-sub niche with a loyal base |
| **JT — MRL sponsorship/affiliate** | $2,000–10,000/mo [W] | 16+ in-corpus mentions; tracked `?bg_ref=` links; MRL is a 30-product store priced to $1,500; share rate unknown — if MRL does $30–100K/mo and JT gets 5–15% |
| **JT — EoT coaching (his share)** | $2,500–20,000/mo [W] | 4 tiers, prices hidden; high-ticket coaching norms ($100–500/mo group tiers; $1–3K/mo top tier); 5–30 clients is the only honest range |
| **JT — total** | **≈ $8K–45K/mo; central read ≈ $15–20K** [W] | AdSense is his *smallest* rail; MRL + coaching dominate if the assumptions hold |
| **Stobbs — AdSense (2 channels)** | $450–1,500/mo [C] | UCon (128K subs, 902 videos; the 496-video sample gave median 8.8K, recent 9K–95K/video) → 100–300K views/mo × $1–3 RPM; UC (11K subs, 25 videos): low current cadence (median ~1.6K on recent uploads) adds ~$50–300 |
| **Stobbs — books** | $1,000–8,000/mo [W] | the description is the book link only; both volumes + compendium live; 50–400 units/mo × ~$8–15 blended author royalty. (Lifetime, Vol I: ~$130K–380K — §2.1.4.) |
| **Stobbs — Rumble** | $0–500/mo [W] | 1.68K followers; paid-subscription status unverified (JS wall) |
| **Stobbs — total** | **≈ $1.5K–9.5K/mo; central read ≈ $2.5–4.5K** [W] | book-first; the 2026 publishing acceleration (2 volumes in 4 months) pushes toward the upper bound |
| **Berman — History Valley Patreon** | $1,000–8,000/mo [W] | 54.1K subs; 8 tiers $1–300 (verified, live since 2021); 150–700 members at blended $5–15 |
| **Berman — AdSense + affiliate** | $300–1,300/mo [C]/[W] | 665 videos, 2–4/day, 4–5K views each within 24h → 300–800K views/mo × $1–3 RPM; + guest-book `link.amazon` commissions (rates unknown) |
| **Berman — total** | **≈ $1.5K–9K/mo; central read ≈ $3K** [W] | the classic long-form Patreon anchor |
| **Demon Erasers (Brian)** | $300–1,200/mo [C] | 66.5K subs, ~20K views/recent upload → AdSense only |
| **AlphaTalkz (Vitaliy)** | $400–2,500/mo [W] | 42.1K subs at ~1.7K views/video (AdSense $30–100) + Patreon $3/$10/$20 at 50–300 members + book/affiliate |
| **JasonJack** | $500–2,500/mo [W] | 35.4K subs, ~18.7K views/video (AdSense $300–800) + self-pub book (unknown) |
| **TuneThyHeart (Aaron)** | $300–1,500/mo + EoT share [W] | 8.44K subs; Cash App/PayPal direct (verified); the coaching JV is his major rail |
| **TempleMaintenanceJosh** | $0–200/mo (channel) + **MRL store = his business** [C] | 3.81K subs, ~184 views/video — the channel is top-of-funnel for the 30-product store |
| **Var Valley** | ≈ $0–100/mo [C] | 887 subs, dormant since 2026-05-29 |

### 4.3 Network-level read (all figures above are estimates)

- **Network total: roughly $20K–60K/mo, central read ~$25–35K** (the components' [W] ranges sum to $12.5K–71.5K; the network figure is a narrowed central read, not their sum) — dominated by JT's stack (~half to two-thirds of the range) and by the uncertainty in the two hidden rails. The lower bound assumes the coaching/sponsorship rails are modest; the upper bound assumes they are what high-ticket norms suggest.
- **The funnel is intact and accelerating on the book side:** Nephilim/clown content (the hook) → timeline/preterism (the faith claim) → Heinsohn "evidence" (the archaeology) → **books + paywalls** (the exit). Two new book releases in four months (Aug + Dec 2026), zero new crowdfunding, the funnel link unchanged — this is a mature, low-marginal-cost publishing operation, not a one-off project.
- **The transparency asymmetry is the map's most reliable feature:** the smallest rails (merch, AdSense) are fully priced and public; the two rails likely carrying the most money (EoT, MRL) publish nothing. Any future verification effort should target those two.
- **Scale corrections matter for the "who's making money" question:** Stobbs — previously profiled as an 11K-sub micro-channel — actually operates ~139K subs across two channels with 11.46M lifetime views on the bigger one. He is the network's largest *content* base (by views), even though JT is the largest *monetization* stack.

---

## 5. What the money map shows (analysis)

1. **The theory is a product with a complete funnel, and the funnel is working.** GoFundMe (2023, £12,758) → Vol I (2024) → 46-episode series + 902-video machine + cross-podcast circuit → Vol II (Aug 2026) + Complete Works (Dec 2026) → series-shelf cross-sell → 9 machine-translated editions. The BSR improvement on Vol I (#695K → #281K in ~4.5 months; the Dec 5 snapshot is 4 days *after* the Dec 1 compendium release) is the cleanest independent evidence that the new volumes are pulling demand, not just sitting on the shelf. The "Get The Book" link not being re-aimed is a tell: he no longer needs the funnel link — Amazon's own series shelf does the routing.
2. **JT monetizes the *state* of investigating, and now the *trade* itself.** His stack sells the investigating state (Patreon uncensored tiers, the Mixtape's raw speculation, the countdown content) — as `06-claims-and-rhetoric.md` §8 describes rhetorically. The EoT coaching business adds a second-order move: selling the *next generation* of faith-based creators the systems to build their own audiences ("No shortcuts. No manipulation. No selling your soul for reach."). The niche is now self-reproducing commercially — new entrants are recruited, not just converted.
3. **The sponsor is inside the house.** Modern Roots Life is not a generic supplement ad: the founder runs his own channel (TempleMaintenanceJosh, 3.81K subs) that manufactures the product, JT co-hosts a podcast branded around the brand, and the brand's site carries JT's tracked links and a funnel URL. The supplement rail and the eschatology rail share an audience and, visibly, at least one person's time. (The "Josh Trux" surname on air has no web record — the public name is "Josh" / @templemaintenancejosh.)
4. **The legacy is free; the commerce is new.** Heinsohn's, Fomenko's, and Rohl's publishing infrastructure is dead (503s, NXDOMAINs, "Go Away!"); their texts circulate second-hand and drive-by. Only Velikovsky remains in continuous trade print. The 2026 KDP stack does not compete with the legacy — it *consumes* it as free raw material (the 2011 Heinsohn presentation is the entire archaeological premise) and captures the value at the point of sale.
5. **The niche has a market structure.** A rebuttal book (*"Did the Nephilim Look Like Clows?: A Review of Paul Stobbs' Theory"* 🟡) appearing on Amazon's own related-items shelf means the audience is large enough to sustain a counter-publication — the same dynamic that produced the Truthunedited dispute (Apr 2024) at the channel level. The boundary of this ecosystem is not academia (absent) but the larger Christian-eschatology niche, where the money — and the disputes — actually happen.
6. **What the numbers cannot say.** No payment data is public for any rail; Patreon hides member counts; EoT and the Mixtape publish no prices; the MRL share is unstated; non-Amazon book sales are invisible. Every figure in §4.2 is therefore a range built from verified inputs (prices, counts, view distributions) and stated assumptions — useful for *relative* comparison (JT > Stobbs > Berman > supporting cast; books+content > merch; hidden rails > visible rails) and not for point estimates.

---

## 6. What cannot be known (open questions + access failures)

| Question | Why it's open (2026-12-05) |
|---|---|
| EoT coaching tier prices | Hidden behind Stripe/Calendly; no Wayback snapshots of the domain exist; no third-party publication found |
| Mixtape (Telegram) price | Not on t.me, the site, video descriptions, or EoT; premium status corpus-verified only 🟡 |
| Patreon member counts (JT, Berman, Vitaliy) | Platform-wide: not exposed to anonymous viewers (HTML, RSC payload, API, Wayback all checked) |
| MRL "Subscriber Squad" price + JT's sponsorship share | Cloudflare challenge; no terms published on either site |
| JasonJack's book details (publisher/ISBN/price) | Amazon search + Google Books bot-blocked; existence verified from his channel page only 🟡 |
| Amazon price history / full sales ranks for the 2026 volumes | Single-day snapshots; BSR is a volatile daily proxy |
| Stobbs' Rumble paid-subscription status | Video lists and subscription UI are JS-gated |
| Instagram/X follower counts (JT) | JS-gated; logged as failures, not estimated |

Full access-failure logs: `raw/research_financials_books.md` §10 and `raw/research_financials_platforms.md` §6.

---

*Companion files: [`03-creators.md`](03-creators.md) (who), [`07-the-machine.md`](07-the-machine.md) (how the content is made), [`06-claims-and-rhetoric.md`](06-claims-and-rhetoric.md) (what is argued), [`05-assessment.md`](05-assessment.md) (what the claims are worth). Sources: [`SOURCE_LOG.md`](SOURCE_LOG.md) §C3.*
