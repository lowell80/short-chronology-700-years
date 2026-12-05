# Web Verification Report — 2026-12-05 live re-check of dossier claims

All 14 targets fetched successfully (no blocks). Method: curl with browser UA; YouTube Data API v3 (key from ~/.ytkey); handle→channelId resolved from channel page HTML.

## TOP FINDINGS

**CONTRADICTED (dossier is wrong):**
1. **ucon subscriber count swap**: UnderstandingConspiracy is **128,000** subs, not "11K"; Understanding Creativity is **11,000** subs, not "128K". The two figures are transposed between the two channels in our dossier.
2. **ucon totalViewCount**: **11,462,732**, not "20,585". The recorded figure is confirmed to be a misread (suspicion validated).
3. **ucon videoCount**: **902**, not "496 live public videos".
4. **Ken Ammi rebuttal book (B0F23ST1FX)**: **3.0★ / 4 ratings**, not "3.0★/274". The identical "274" was indeed a copy-paste artifact from Vol I.
5. **modernrootslife.com/products.json**: **30 products / 159 variants, $0.50–$1500.00**, not "96 SKUs, $4.77–$199.77".
6. **jtfollowsjc.com merch**: all 6 products are **$30.00**; no $32.00 shirt exists.
7. **Complete Works (B0HS1DP8ST)**: live page shows **no star rating / no review count** — "4.3★" is not supported by the live page.

**New exact numbers worth recording:**
- @jtfollowsjc: 71,000 subs / 637 videos / **8,100,090 total views**; channel ID `UCAjAr9yjp1UsgVKeDIS0cUA`
- ucon: 128,000 subs / 902 videos / 11,462,732 views; Understanding Creativity: 11,000 subs / 25 videos / 297,654 views
- Amazon BSRs: Vol I #312,484 in Books (#6 Demonology & Satanism); Vol II #128,296; Complete Works #272,666; Ammi #4,421,923
- Patreon tiers confirmed: $0 / $5 / $25 / $50 per month (+ annual $48/$240/$480)
- Rumble exacts: 3,861 and 1,685 followers
- GitHub repo is **thepreterist/preteristcomentedbible** (not Preterist-Central); 67 JSON = 66 book files + `Books.json` index

---

## 1. YouTube @jtfollowsjc — CONFIRMED
- CLAIM: 71K subs; 361 long-form (637 incl. Shorts)
- SOURCE: `https://www.googleapis.com/youtube/v3/channels?id=UCAjAr9yjp1UsgVKeDIS0cUA` (handle resolved from `https://www.youtube.com/@jtfollowsjc`)
- RESULT: subscriberCount **71000**, videoCount **637**, viewCount **8100090**
- VERDICT: **confirmed** (637 total matches; 361 long-form split not API-exposable)

## 2. YouTube UCUrZu_iac9wA2bgUfbAPw9w (UnderstandingConspiracy) — CONTRADICTED (3 figures)
- CLAIM: 11K subs; 496 videos; 20,585 total views
- SOURCE: `https://www.googleapis.com/youtube/v3/channels?id=UCUrZu_iac9wA2bgUfbAPw9w`
- RESULT: subscriberCount **128000**, videoCount **902**, viewCount **11462732**
- VERDICT: **contradicted** on all three. 11K/20,585 were misreads; 128K belongs here, not to UC.

## 3. YouTube UCXhtMEadSkgCX0uUEURwedg (Understanding Creativity) — CONTRADICTED
- CLAIM: 128K subs
- SOURCE: `https://www.googleapis.com/youtube/v3/channels?id=UCXhtMEadSkgCX0uUEURwedg`
- RESULT: subscriberCount **11000**, videoCount **25**, viewCount **297654**
- VERDICT: **contradicted** (11K, not 128K — transposed with ucon)

## 4. GoFundMe — CONFIRMED
- CLAIM: £12,758 from 177 donations (goal £15,000)
- SOURCE: `https://www.gofundme.com/f/the-nephilim-looked-like-clowns-book-project`
- RESULT: page shows **£12,758**, **177 donations**; embedded JSON: `"amount":12758`, `"amount":15000` (goal), `"amount":177`
- VERDICT: **confirmed**

## 5. Amazon — MIXED (not bot-blocked; all 4 pages fetched, 200 OK)
- SOURCE: `https://www.amazon.com/dp/<ASIN>` (browser UA)
- a. **B0D8FPB89G (Vol I)**: 4.7★ **(274)** — **confirmed**; price **$39.99** (used from $34.98); BSR **#312,484 in Books**, #6 in Demonology & Satanism
- b. **B0HF8GPXR7 (Vol II)**: 4.6★ **(16)** — **confirmed**; price **$29.99**; BSR #128,296 in Books
- c. **B0HS1DP8ST (Complete Works)**: page shows **no rating and no review count** — **contradicted/unverifiable** (4.3★ not present live); price $39.99; BSR #272,666 in Books
- d. **B0F23ST1FX (Ken Ammi)**: **3.0★ (4)** — star rating confirmed, count **contradicted**: 4 ratings, not 274. Price $20.00; BSR #4,421,923 in Books

## 6. shopmmca.com — CONFIRMED
- CLAIM: JT hat $30.99; copy names "Joe Telford"
- SOURCE: `https://www.shopmmca.com/shop/p/jt-follows-jc-hat`
- RESULT: price **$30.99** (og:price:amount=30.99 USD); "Joe Telford" present in page copy; product title "JT Follows JC Hat"
- VERDICT: **confirmed**

## 7. t.me — CONFIRMED
- SOURCE: `https://t.me/jtfollowjc`, `https://t.me/jtsmixtape` (plain curl)
- RESULT: "**974 subscribers**"; "**441 members, 19 online**"
- VERDICT: **confirmed** (both)

## 8. Rumble — CONFIRMED
- SOURCE: `https://rumble.com/user/jtfollowsjc`, `https://rumble.com/user/UnderstandingConspiracy`
- RESULT: page text "3.86K Followers" (JSON `"followers":3861`); "1.68K Followers" (JSON `"followers":1685`)
- VERDICT: **confirmed** (both)

## 9. TikTok — CONFIRMED (not blocked this time)
- CLAIM: 106,300 followers
- SOURCE: `https://www.tiktok.com/@jt_follows_jc`
- RESULT: embedded JSON `"followerCount":106300`
- VERDICT: **confirmed**

## 10. Wikipedia — Velikovsky birth year
- CLAIM: dossier internally contradictory (1894 in 01-core-theory.md; 1895 in SOURCE_LOG.md + raw/research_financials_books.md)
- SOURCE: `https://en.wikipedia.org/wiki/Immanuel_Velikovsky`
- RESULT: infobox and lead: **born 1895-06-10** (Vitebsk, Russian Empire); Category:1895 births
- VERDICT: **1895 is correct** — 1894 in 01-core-theory.md is the error

## 11. GitHub preteristcomentedbible — CONFIRMED (repo location differs)
- CLAIM: "whole KJV as 67 JSON files, 31,102 verses" (dossier implies Preterist-Central org)
- SOURCE: GitHub search API → repo is **`thepreterist/preteristcomentedbible`** (`https://github.com/thepreterist/preteristcomentedbible`); git trees API `?recursive=1`
- RESULT: 69 JSON files total = **67 under `bible/kjv/`** (66 book files + `Books.json` index of 66 book names) + 2 package files. Fetched all 67 raw files and counted: **31,102 verses** exactly.
- VERDICT: **confirmed** (67 verse-JSON files, 31,102 verses); correct the org name to `thepreterist`

## 12. Patreon — CONFIRMED
- CLAIM: tiers $0/$5/$25/$50
- SOURCE: `https://www.patreon.com/JT_Follows_JC` (page HTML contains full tier JSON)
- RESULT: reward `amountCents` = **0** ("Everyone"), **500** ($5, +$48/yr), **2500** ($25, +$240/yr), **5000** ($50, +$480/yr)
- VERDICT: **confirmed**

## 13. modernrootslife.com/products.json — CONTRADICTED
- CLAIM: 96 SKUs, $4.77–$199.77
- SOURCE: `https://modernrootslife.com/products.json`
- RESULT: **30 products, 159 variants**; variant prices **$0.50 min – $1500.00 max**
- VERDICT: **contradicted** (neither SKU count nor price range matches)

## 14. jtfollowsjc.com — PARTIALLY CONFIRMED
- CLAIM: $30.00/$32.00 shirts, $30.00 hats; /members-only/ 404
- SOURCE: `https://jtfollowsjc.com` + Store API `https://jtfollowsjc.com/wp-json/wc/store/v1/products`
- RESULT: 6 products (men's/women's tank tops, unisex hats, men's/women's T-shirts), **all priced $30.00**; **no $32.00 product**; `https://jtfollowsjc.com/members-only/` → **HTTP 404**
- VERDICT: **$30.00 confirmed; $32.00 contradicted (not found); /members-only/ 404 confirmed**

---
*Verification run: single pass, all sources live. No fetches blocked (Amazon/TikTok/Patreon all served 200).*
