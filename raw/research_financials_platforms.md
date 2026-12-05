# Platform Financials — "Follow the Money" (all non-book rails)

> **Correction (2026-12-05, post-integration):** the §2.1/§7 framing that the UCon catalog was "backfilled"/consolidated in from Understanding Creativity on Dec 4→5 is **retracted**. UCon's channel-header counter *still* reads "5 videos" on 2026-12-05 while the live /videos tab lists 496 — a real transfer would have updated it. The simpler explanation: the Dec 4 "5 videos" was a stale counter (misread), and UC's "902 videos / 11.46M views" header is stale in the same way (live tab ≈ 25). No transfer event is established. Solid facts: UCon = 496 live public videos (yt-dlp 2026-12-05); UC = 128K subs, ~25 live videos, header counters untrustworthy.

> Direct web fetches, **2026-12-05 UTC** (all access dates below are 2026-12-05 unless noted). Companion to `research_web_notes.md` (2026-12-04) and `03-creators.md`. Scope: every *platform* revenue rail of the live network — YouTube, Patreon, Telegram, Rumble, merch, coaching, sponsorship, direct donations. Book sales are treated only where the book is the platform's product (ucon).
>
> **Method:** `curl` (desktop/mobile UAs) + `yt-dlp 2026.07.04` + JSON-LD / Next.js RSC payload extraction from Patreon/Shopify/Squarespace pages + Wayback CDX. No logins, no JS rendering. Where a page is JS-gated (Patreon member counts, Rumble video lists, Instagram/X follower counts, EoT Stripe checkout prices, Amazon product pages) the failure is logged in §6 rather than guessed.
>
> **Estimates:** every revenue figure in §5 is an **estimate**, not a verified payment amount. Methodology is given per rail; confidence is marked: **[C]** = constrained by two or more independent data points, **[W]** = wide, one data point + niche priors.

---

## 1. JT_FOLLOWS_JC (@jtfollowsjc)

### 1.1 YouTube — AdSense base layer
- Channel: `https://www.youtube.com/@jtfollowsjc` (ID `UCAjAr9yjp1UsgVKeDIS0cUA`). **71K subscribers** (channel page, 2026-12-05). Description: "Christ Follower. Content creator & Podcaster. On IG, Tiktok and Telegram too!"
- Video count: 2026-12-04 dossier says 637 (channel header); today's `yt-dlp` long-form playlist count = **361** (the remainder are Shorts, which YouTube lists separately). Both figures recorded.
- Recent-view distribution (yt-dlp, 40 most recent long-form videos + shorts, 2026-12-05): **median 10,000; mean 25,097; max 407,000** (Short: "Old books might be key discovering America's #hiddenhistory"); min 3,900. Notable: Ep-100-level content 10K–32K; "JT's Mix Tape Bonus" episodes ~10K each; guest collabs (JasonJack 32K; ucon Lego Movie 24K).
- No public evidence of monetization status; AdSense eligibility not displayed. Treated as monetized (dossier assumption; channel size makes it near-certain).

### 1.2 Patreon — `patreon.com/JT_Follows_JC`
Live page + embedded Next.js payload (fetched 2026-12-05). Campaign metadata: campaign ID **12340780**, vanity `JT_Follows_JC`, **published 2025-03-05**, monthly USD pricing, free tier offered. Tiers (verified from `rewards` JSON):

| Tier | Price | Notes (from tier text) |
|---|---|---|
| Free | $0 | community access |
| Uncensored Content | **$5/mo** (annual option shown as $48/yr) | "uncensored" episodes/content |
| Gold Member | **$25/mo** | |
| Support My Ministry | **$50/mo** | includes a T-shirt |

- **No member count is publicly exposed** — not in the live HTML, not in the RSC payload, not via the Patreon API endpoint (`patreon.com/api/campaigns/JT_Follows_JC` → 404), not in Wayback snapshots. This is a platform-wide pattern: Patreon hides creator member counts from anonymous viewers.
- Campaign age: live ~9.5 months as of 2026-12-05 (launched 2025-03-05).

### 1.3 Telegram — public channel + Mixtape
- **`t.me/jtfollowjc`** (main channel, via his Linktree): title "JTFOLLOWSJC"; description "Take no part in the unfruitful works of darkness, but instead expose them. Ephesians 5:11"; **974 subscribers** (public preview page, 2026-12-05).
- **`t.me/jtsmixtape`** (JT's Mixtape — the premium show; link appears in his video descriptions): title "JT's Mix Tape"; **"441 members, 22 online"** (public group preview, 2026-12-05). The Mixtape is a *group* (members), not a channel (subscribers).
- **Mixtape price: not published** anywhere fetchable (no price on t.me, in video descriptions, on jtfollowsjc.com, or on EoT). Corpus references call it a "premium Telegram show" — the premium status is corpus-verified; the price is not web-verified. 🟡
- The "Mixtape" also runs as a free YouTube episode series (e.g., *JT's Mix Tape Episode 73 — Portals to Hell and Bigfoot*, 2026-12; free on YouTube; the Telegram group is the paid/inner layer).

### 1.4 Merch — `jtfollowsjc.com` (Shopify)
- Home + `/product-category/mens-shirts/`, `/womens-shirts/`, `/hats/` fetched 2026-12-05. Current catalog prices (verified):

| Product | Price |
|---|---|
| "Jesus Said There Would Be Haters" Men's T-shirt / Tank | $30.00 / $32.00 |
| "Jesus Said There Will Be Haters" Women's T-shirt / Tank | $30.00 / $32.00 |
| "Jesus Said There Would Be Haters" Unisex Flexfit Hat | $30.00 |
| "JT Follows JC" Unisex Flexfit Hat | $30.00 |

- **`/members-only/` returns 404**, and the homepage "Members Only" button is a **dead link** (`href="#"`). So the "Members Only" paywall section seen on 2026-12-04 is not currently a live storefront page; the paywall function is handled by the Patreon tiers + Mixtape group.
- Product detail pages 404 on direct fetch (Shopify bot-protection on detail routes); category-level prices above are the verified figures.
- **Second merch channel — `shopmmca.com`** (Mann Made Christian Apparel, Squarespace): sells a **"JT Follows JC Hat" at $30.99** (JSON-LD `offers.lowPrice/highPrice: 30.99 USD`, 2 offers). The product copy says: *"Inspired by Truth content creator **Joe Telford**, JT Follows JC logo is available for customization… You can find Joe Telford's content on all platforms at @JTfollowsJC."*
  - 🟡 **Identity note:** the merchant identifies JT as "**Joe Telford**," which matches his own Linktree's personal Facebook link (`facebook.com/joe.telford`). This is a third-party (vendor) identification, not a self-published real name. It is the first concrete name found in the web record for "JT" (the 2026-12-04 dossier found none; Bing "Joe Telford" returns namesakes). Flagged single-source, vendor-sourced.

### 1.5 Echoes of Truth Network — `echoesoftruthnetwork.com` (the high-ticket rail)
- Fetched `/`, `/join`, `/coaching`, `/about` (2026-12-05). JSON-LD `Organization`: "faith-based coaching for creators"; **founders: `TuneThyHeart` and `JTfollowsJC`** (structured data).
- `/join` page text lists **four tiers**: (1) **Insight Access** (community + on-demand library), (2) **Foundation Coaching** (monthly group call, private community, 24h messaging), (3) **Alignment Coaching** (+ monthly 1-on-1 video call, platform audits, personalized prayer/spiritual guidance), (4) **Stewardship Coaching** (+ promotion with EoT, two 1-on-1s/month, same-day support).
- JSON-LD `OfferCatalog` exposes the three paid tiers' purchase endpoints only:
  - Foundation Coaching → `https://buy.stripe.com/6oUcMYeWs12zgnl8105EY00`
  - Alignment Coaching → `https://buy.stripe.com/28EaEQ4hO4eLc753KK5EY01`
  - Stewardship Coaching → `https://calendly.com/echoesoftruthnetwork/stewardship-coaching-discovery-call`
- **No prices are exposed** in page HTML, JSON-LD, the Stripe checkout shells (fetched; JS-only), the Wayback Machine (no snapshots of the domain exist in CDX), or third-party search (Bing, 2026-12-05). Prices are intentionally hidden behind Stripe/Calendly.
- This is a joint venture with **TuneThyHeart** (Aaron) — see §5 for his channel.

### 1.6 Modern Roots Life — the sponsor / "Ancient Roots of Life and Wellness"
- `modernrootslife.com` is a **Shopify store: 96 live products** (`/products.json`, fetched 2026-12-05). Categories: lab-tested herbs, minerals, salts, magnesium, liver, shilajit, bee products, **EMF/biohacking** items. Visible price range **$4.77–$199.77** (many `.77`-priced SKUs).
- **JT's funnel link:** `https://modernrootslife.com/jtfollowsjc` exists (fetched; resolves to the standard MRL homepage — no JT-specific catalog page content is exposed). His video descriptions use a tracked affiliate link: `https://modernrootslife.com/?bg_ref=rVWsBoOfcF` (seen in the Mixtape Ep 73 description, "Please support our sponsor Modern Roots Life").
- **Ownership:** the MRL pages name "**Josh**" (coaching-calls page: "Free consult with Josh"; the `templemaintenancejosh` channel says "We do manufacture all of our own supplements"). **No page names "Josh Trux"** and a Bing search for "Josh Trux" (2026-12-05) returns **no match** — the surname "Trux" (as used on-air in the corpus) is **not present in the public web record**. The MRL founder is the YouTube/TikTok `@templemaintenancejosh` (see §5.5). The JT↔MRL relationship is *sponsorship* (tracked ref links in JT's descriptions) + shared on-air hosting; no corporate ownership is stated on either site.
- **`/pages/subscriber-squad`** (MRL's subscription-box page): **blocked by Cloudflare challenge** (2026-12-05). Existence of a recurring "Subscriber Squad" program is confirmed by the page's presence in MRL's nav; its price is not.

### 1.7 Rumble
- `rumble.com/user/jtfollowsjc` — **live, verified account, 3.86K Followers** (server-rendered header, 2026-12-05). Video list is JS-gated (not enumerable via curl).

### 1.8 TikTok / Instagram / X
- **TikTok `@jt_follows_jc`: 106,300 followers** (embedded `followerCount`, 2026-12-05). Note: the 2026-12-04 dossier cites "200,000+ (Oct 2023, single source — Chuck Shute)" — the current verified count is 106.3K.
- Instagram `instagram.com/jtfollowsjc` and X `x.com/jtfollowsjc`: HTTP 200 but JS-gated — **follower counts not extractable** without a browser. Logged as failures, not estimated.

### 1.9 JT rail summary (verified)
| Rail | Verified state (2026-12-05) |
|---|---|
| YouTube | 71K subs; 361 long-form + shorts; recent median 10K views/video |
| Patreon | 4 tiers: $0 / $5 / $25 / $50 (launched 2025-03-05); member count hidden |
| Telegram | public channel 974 subs; Mixtape group **441 members** |
| Mixtape price | not published 🟡 |
| Merch (own site) | shirts/tanks $30–32; hats $30; "Members Only" link dead (404/#) |
| Merch (MMCA) | $30.99 hat; vendor calls JT "Joe Telford" 🟡 |
| EoT coaching | 4 tiers; 3 paid purchase endpoints (2× Stripe, 1× Calendly); **prices hidden** |
| MRL sponsorship | 96-SKU Shopify store, $4.77–$199.77; tracked `?bg_ref=` links in JT's videos |
| Rumble | 3.86K followers, verified |
| TikTok | 106.3K followers |
| IG / X | present; counts not extractable (JS wall) |

---

## 2. UnderstandingConspiracy / ucon (Paul Stobbs)

### 2.1 YouTube
- `https://www.youtube.com/@uconspiracy` (ID `UCUrZu_iac9wA2bgUfbAPw9w`, resolves to "UnderstandingConspiracy"): **11K subscribers** (channel page, 2026-12-05 — unchanged from 2026-12-04). Channel's displayed total view count: **20,605** (stale platform field — individual videos show far more; see below).
- **Video count discrepancy:** the 2026-12-04 dossier recorded "5 videos" on the channel. Today's `yt-dlp` playlist count is **496 videos**. The channel's video tab is now fully populated (the 2026-12-04 "5 videos" figure appears to have been a misread of a filtered/limited view, or the channel backfilled its uploads). Recorded as-is; both dates are on the file.
- Recent view counts (yt-dlp, 2026-12-05): "The Elites Are The Least Of Our Worries" **95,000**; "The Nephilim Looked Like Clowns - 46 - The Sandown Clown" **90,945**; "The Mysterious Laurel Canyon Hippie Psyop" 40,288; typical podcast-collab uploads 9,000–40,000 (e.g., 9,100 / 14,000 / 12,000 / 13,000 / 17,000 / 16,000 / 23,000 / 10,000 across a 2026-11/12 batch). He runs a **46-episode "Nephilim Looked Like Clowns" series** and appears as a guest on dozens of other channels' podcasts (SixSensory, 21CD, CFR Network, Forbidden Knowledge News, CYPHERS, JT's channel, etc.) — the 496-video count is substantially cross-promoted upload volume.
- Related channel: `@UConspiracyClips` — **2.73K subscribers** (sidebar data, 2026-12-05).
- Channel description (2026-12-05): "Creator of the 'Nephilim Looked Like Clowns' Theory and Author of the book with the same name. Get The Book Here!: https://shorturl.at/7HKtA. Proverbs 3:13…" — **no Patreon, Telegram, or other platform links in the description today** (the 2026-12-04 dossier's "Patreon, Telegram, Teespring/PayPal" list for ucon was corpus-derivative; none of those links appear in current channel data).

### 2.2 The book funnel (the platform's product)
- `shorturl.at/7HKtA` resolves (verified 2026-12-05) to **Amazon ASIN B0D8FPB89G** — *The Nephilim Looked Like Clowns: Volume I: The History* (Stobbs, Paul).
- **NEW since 2026-12-04: Volume Two is live.** The 2026-12-04 JT×ucon episode ("Psyops, The Joker & The Little Season") promotes "The Nephilim Look Like Clowns **Volume Two**," and ucon's *Nephilim - 46* video description (2026-08-18, 90,945 views) carries an **Amazon Audible link: ASIN B0FJBLNW3F**. Amazon product pages themselves are bot-blocked to curl (2026-12-05), so **both volumes' current prices are not verified**. The book funnel now runs Vol I (Amazon, 2024) + Vol II (Amazon/Audible, promoted through 2026-12).
- Amazon access failures logged: `amazon.com/dp/B0FJBLNW3F` and search-redirect fetches returned bot-check pages (2026-12-05).

### 2.3 Rumble
- **`rumble.com/user/UnderstandingConspiracy` is LIVE** (the 2026-12-04 dossier's guessed handles 404'd; the correct handle is the full name). **1.68K Followers** (server-rendered header, 2026-12-05). Rumble internal user ID **171352178**. Video list and any paid-subscription status are JS-gated — not enumerable via curl.
- `rumble.com/user/ucon` also exists (200) but shows no follower data; identity unconfirmed — not relied upon.

### 2.4 Other rails
- **Patreon:** no `patreon.com/…` link found in the channel description, the channel page (14 generic `patreon` string hits are platform boilerplate), or in sampled 2026 video descriptions. **No ucon Patreon located as of 2026-12-05.** (The dossier's "Patreon" for ucon was corpus-derivative.)
- **Telegram / Teespring / PayPal:** no public links found in current channel data. The 2026-12-04 corpus-derivative list is **not confirmed** by any live page.
- **GoFundMe (historical, complete):** £12,758 / 177 donations (2026-12-04 verified) — closed; not a live rail.

### 2.5 ucon rail summary (verified)
| Rail | Verified state (2026-12-05) |
|---|---|
| YouTube | 11K subs; 496 videos; recent range 9K–95K views/video |
| Books | Vol I (ASIN B0D8FPB89G) + **Vol II (Audible ASIN B0FJBLNW3F)**; prices unverified (Amazon bot-block) |
| Rumble | 1.68K followers; video list JS-gated; paid status unknown |
| Patreon | **none located** (corpus claim unconfirmed) |
| Telegram/Teespring/PayPal | **none located** (corpus claims unconfirmed) |
| Clips channel | @UConspiracyClips 2.73K subs |

---

## 3. Var Valley / History Valley (Jacob Berman)

### 3.1 Var Valley — `@VarValley` (ID `UCO7OI7ihPc4AqDnfIMOVFXQ`)
- **887 subscribers** (channel page, 2026-12-05; unchanged from 2026-12-04).
- Channel header shows 28 videos; `yt-dlp` playlist count today = **12** (some uploads since made private/removed). RSS: **last upload 2026-05-29** — the channel has been dormant ~6 months. The Heinsohn video (t3RD4pZF8BU) now at **13,028 views** (was 13,021 on 2026-12-04).
- Description carries no Patreon/sponsor links. No monetization rail is visible on the channel itself.

### 3.2 History Valley — `@History-Valley` (ID `UC4yzcsaYuPJfPymf2arGCng`)
- **54.1K subscribers** (channel page, 2026-12-05; matches 54,100 on 2026-12-04). **665 videos**; upload cadence ~2–4/day (RSS 2026-12-05: two videos same day; e.g., "Paul The Apostle Was Like Moby Dick… | Dr. David Trobisch" uploaded 2026-12-05, 4,581–4,601 views within a day; "Plagiarizing For The Lord" same day).
- **Patreon located: `patreon.com/HistoryValley`** (linked in every video description; page fetched 2026-12-05). Campaign **published 2021-03-03**. Summary: "Hello, welcome to my Patreon page my name is Jacob Berman… I am a video content creator on YouTube and an independent researcher…" Tiers (verified from `rewards` JSON):

| Tier | Price/mo |
|---|---|
| Free | $0 |
| Tier I | $1 |
| Tier II | $5 |
| Tier III | $10 |
| Tier IV | $20 |
| Tier V | $30 |
| Tier VI | $60 |
| Tier VII | $100 |
| Tier VIII | $300 |

- Member count not publicly exposed (same Patreon platform limit as JT).
- Other rails in every description: **Discord community** (`discord.com/invite/pHYQZebhN5`) and **sponsored Amazon book links for guests** (e.g., Trobisch's book B0165apRF via `link.amazon/…`) — an affiliate/endorsement rail, no rate visible.
- No "Trux"/MRL connection; Berman's monetization is Patreon + AdSense + guest-book affiliate links.

---

## 4. Supporting cast (brief monetization notes)

### 4.1 Demon Erasers — `@demonerasers` (ID `UCY3OHChmCoHndGbtWlGteUw`) — Brian "Bennis the Menace"
- **66.5K subscribers, 225 videos** (channel page, 2026-12-05). Nephilim/demons content (Krampus, "Lost Children"). Recent video "Nephilim Origins Of Krampus" (2026-11-28): **19,774 views**. No Patreon/donation links in sampled descriptions. AdSense is the visible rail.

### 4.2 Alpha Talkz — `@AlphaTalkz` (ID `UCugzOLEKcX-W0KgblYon5tw`) — Vitali/Vitaliy
- **42.1K subscribers** (channel page, 2026-12-05). Recent video (2026-11-23): 1,659 views — a large sub base with modest current per-video reach.
- **Patreon located: `patreon.com/AlphaTalkz98`** (linked in video descriptions; fetched 2026-12-05). Campaign **published 2022-01-10**. Tiers: **Free / Bronze $3 / Silver $10 / Gold $20** per month. Member count not exposed.

### 4.3 Jason Jack — `@JasonJack` (ID `UCH2STZjzRvBEOcPLug_CruQ`)
- **35.4K subscribers, 417 videos** (channel page, 2026-12-05). Recent video (2026-11-30): 18,703 views. Channel description advertises his self-published book **"In Spirit and Truth: A Seeker's Path to Jesus Christ"** (covered chapter-by-chapter in his videos) — a direct book-sale rail, price not verified.

### 4.4 Tune Thy Heart — `@TuneThyHeart` (ID `UCl9ZhdU7fKZLQOodaXLvpYA`) — Aaron
- **8.44K subscribers, 85 videos** (channel page, 2026-12-05). "Spiritual warfare in 432hz" — 432Hz audio content (The Afterglow series; Ep. 51 on 2026-12-05).
- **Direct donations only, per channel description:** "my cash app is **$TuneThyHeart** and my PayPal is **TuneThyHeart@protonmail.com**." No Patreon.
- Co-founder of **Echoes of Truth Network** with JT (§1.5) — his share of the coaching rail is the high-value part of his monetization.

### 4.5 TempleMaintenanceJosh — `@templemaintenancejosh` (ID `UCfNQ8T0HXEcJeKtC6tZ3k8w`) — "Josh" (Modern Roots Life)
- **3.81K subscribers, 143 videos** (channel page, 2026-12-05). Sleep/hormone/supplement content; recent video: 184 views — the channel is a *marketing* asset, not a revenue source in itself.
- Description: "We do **manufacture all of our own supplements**…" — identifies him as the MRL founder. **The MRL store (§1.6) is his revenue vehicle; the channel is its top-of-funnel.** The surname "Trux" is not published anywhere found (see §1.6).

---

## 5. Revenue estimates (all figures are estimates, not verified payments)

Basis conventions:
- **AdSense RPM** (long-form, this niche): $1.00–$3.00 per 1,000 views (conspiracy/eschatology is mid-to-low CPM; US audience skews higher). Shorts: $0.05–$0.15 per 1,000 views.
- **Patreon** assumes 0.5–2% of the *engaged* audience (subs + Telegram + TikTok) as paying members, blended tier price from the verified tier tables.
- Wide ranges are honest: no payment data is public for any rail.

### 5.1 JT_FOLLOWS_JC

| Rail | Estimate | Basis |
|---|---|---|
| YouTube AdSense | **$300–$1,500/mo** [C] | 40 most-recent videos median 10K; at 8–12 uploads/mo that's ~100–300K long-form views/mo × $1–3 RPM; a single viral Short (407K) can add $20–60 in one shot; upside month with 2–3 virals: $1,500+ |
| Patreon | **$1,000–$6,000/mo** [W] | 71K subs + 106K TikTok + 974 TG subs; 150–600 paying members at $5–50 blended ~$6–12 (tiers verified; member count hidden) |
| Mixtape (Telegram) | **$1,400–$4,400/mo** [W] | 441 verified members; price *not* published — if $5/mo: $2.2K; if $10: $4.4K. Corpus confirms it's premium; price unknown 🟡 |
| Merch (jtfollowsjc.com) | **$500–$3,000/mo** [W] | $30–32 AOV (verified); a 20–100 orders/mo range for a 71K-sub niche channel with loyal base |
| Merch (MMCA hats) | **$150–$600/mo** [W] | $30.99 AOV (verified); third-party vendor, unknown order volume |
| MRL sponsorship/affiliate | **$2,000–$10,000/mo** [W] | 16+ in-corpus mentions; tracked `?bg_ref=` links; MRL is a 96-SKU store priced to $199.77; share rate unknown — if MRL does $30–100K/mo and JT gets 5–15%: this range |
| EoT coaching (his share) | **$2,500–$20,000/mo** [W] | 4 tiers; prices hidden; high-ticket coaching typically $100–500/mo group tiers + $1–3K/mo 1-on-1 top tier; a 5–30 client base is the only honest range |
| **JT total** | **≈ $8K–$45K/mo, midpoint ≈ $15–20K/mo** [W] | The MRL + coaching rails dominate if the sponsorship/coaching base is real; AdSense is the smallest rail |

### 5.2 ucon (Paul Stobbs)

| Rail | Estimate | Basis |
|---|---|---|
| YouTube AdSense | **$150–$600/mo** [C] | 496 videos; recent median ~10–15K views/video at high cadence → 100–300K views/mo × $1–3 RPM |
| Book sales (Vol I + II) | **$1,000–$8,000/mo** [W] | The channel's description is now *only* the book link; both volumes live; a 46-episode series + constant guest appearances are a book funnel; at 50–400 units/mo × $8–15 author royalty (self-pub/Audible splits unknown) |
| Rumble | **$0–$500/mo** [W] | 1.68K followers; paid-subscription status unverified (JS wall); AdShare-style payout at this size is small |
| **ucon total** | **≈ $1.2K–$9K/mo, midpoint ≈ $2–4K/mo** [W] | Book-first, AdSense second; his audience is small (11K subs) but the book funnel has been running ~18 months |

### 5.3 Var Valley / History Valley (Berman)

| Rail | Estimate | Basis |
|---|---|---|
| History Valley Patreon | **$1,000–$8,000/mo** [W] | 54.1K subs, 54K+ active subscribers, 8 tiers $1–300 (verified, live since 2021); 150–700 members at blended $5–15 |
| History Valley AdSense | **$200–$800/mo** [C] | 665 videos, 2–4/day, recent 4–5K views each within 24h → 300–800K views/mo × $1–3 RPM (his newer videos are the 4–5K class) |
| Guest-book affiliate links | **$100–$500/mo** [W] | `link.amazon` sponsored book links in every description; commission rates unknown |
| Var Valley | **≈ $0–$100/mo** | 887 subs, dormant since 2026-05-29 |
| **Berman total** | **≈ $1.5K–$9K/mo, midpoint ≈ $3K/mo** [W] | Patreon is the anchor rail |

### 5.4 Supporting cast (one-liners)

| Creator | Estimate | Basis |
|---|---|---|
| Demon Erasers (Brian) | **$300–$1,200/mo** | 66.5K subs, ~20K views on recent uploads → AdSense only (no Patreon visible) |
| Alpha Talkz (Vitaliy) | **$400–$2,500/mo** | 42.1K subs but ~1.7K views/video (low AdSense: $30–100/mo) + Patreon $3/$10/$20 (verified) at 50–300 members |
| Jason Jack | **$500–$2,500/mo** | 35.4K subs, ~18K views/video (AdSense $300–800) + self-pub book sales (unknown) |
| Tune Thy Heart (Aaron) | **$300–$1,500/mo** from donations + **EoT coaching share** | 8.44K subs; Cash App/PayPal direct (verified); the coaching JV is his major rail |
| TempleMaintenanceJosh | **$0–$200/mo** (channel) + **MRL store revenue (his main vehicle)** | 3.81K subs, ~184 views/video; the store's 96 SKUs at $4.77–$199.77 are the business |

### 5.5 Network-level read
- **JT is the economic center of gravity.** His stack is the only one with *four* simultaneous mid/large rails (Patreon + Telegram + merch + coaching) plus a sponsorship. The coaching JV (EoT) and the MRL sponsorship are the two rails with the least public transparency — and likely the largest dollars.
- **ucon's model has flipped from "channel" to "author."** The channel description is now purely a book funnel; the 496-video upload machine (much of it cross-posted) exists to keep the book findable.
- **Berman's model is the classic long-form Patreon** (8-tier ladder to $300/mo, live since 2021) — the most "professional" pricing structure in the network.
- **The supporting cast monetizes thinly** (AdSense + one Patreon each), except the two who are *inside* JT's stack (Aaron via EoT; Josh via MRL).

---

## 6. Access failures (honest log, 2026-12-05)

| Item | What was attempted | Result |
|---|---|---|
| Patreon member counts (JT, HistoryValley, AlphaTalkz98) | Live HTML, Next.js RSC payload, `patreon.com/api/campaigns/<vanity>` (404), Wayback | **Not public to anonymous viewers** — platform-wide limitation, not a scraping miss |
| EoT coaching prices | `/join`, `/coaching`, JSON-LD, both Stripe checkout shells, Wayback CDX (no snapshots exist), Bing | **Not published**; Stripe checkout is a JS shell with no price in the initial HTML |
| Amazon product pages (B0D8FPB89G, B0FJBLNW3F) | Desktop + mobile UAs | **Bot-check page** — book prices unverified; ASINs themselves are verified via video descriptions/redirects |
| Rumble video lists (ucon, JT) | User page, `/videos` subpage, page-2 rel, CDX | **JS-gated** — follower counts are server-rendered (verified); per-video data is not |
| Instagram / X follower counts (JT) | Direct fetch | HTTP 200, JS-gated — **counts not extractable** |
| MRL `/pages/subscriber-squad` | Direct fetch | **Cloudflare challenge** — subscription-box price unverified (program existence confirmed via nav) |
| jtfollowsjc.com product detail pages | Direct fetch | **404 / bot protection** — category-level prices verified instead |
| jtfollowsjc.com `/members-only/` | Direct fetch | **404**; homepage button is a dead `href="#"` |
| "Josh Trux" surname | Bing `"Josh Trux"` | **No match** in the public web record |
| ucon Patreon / Telegram / Teespring / PayPal | Channel page, descriptions, Bing | **Not located** — the 2026-12-04 dossier's list was corpus-derivative and is unconfirmed by any live page |
| Mixtape price | t.me, video descriptions, jtfollowsjc.com, EoT, search | **Not published** — premium status is corpus-verified only 🟡 |
| Wayback CDX (first query) | `web.archive.org/cdx` | One "Temporarily Offline" response; retried queries succeeded; EoT domain has **no archived snapshots at all** |

---

## 7. Discrepancies vs the 2026-12-04 dossier (for the main files)

1. **ucon video count:** 5 (2026-12-04) → **496** (2026-12-05). Either the channel backfilled its catalog or the earlier count read a filtered view. `03-creators.md` §1.2 should be updated.
2. **ucon Rumble:** "no channel located under guessed handles" (2026-12-04) → **`rumble.com/user/UnderstandingConspiracy` is live, 1.68K followers** (2026-12-05).
3. **ucon book:** Volume I only (2026-12-04) → **Volume II live** (Audible ASIN B0FJBLNW3F; promoted in the 2026-12-04 JT×ucon episode).
4. **JT TikTok:** "200,000+ (Oct 2023, single source)" → **106,300 verified** (2026-12-05).
5. **JT identity:** no name found (2026-12-04) → vendor-sourced name **"Joe Telford"** from the MMCA merch listing + his own Linktree's `facebook.com/joe.telford` (2026-12-05, 🟡 single-source, vendor).
6. **Var Valley:** last upload now 2026-05-29 (dormant); yt-dlp count 12 vs header 28.
7. **JT "Members Only":** the section is no longer a live page (404 / dead link).
8. **MRL "Josh Trux":** surname not in the public web record; the founder is `@templemaintenancejosh`.

---

## SOURCES

All accessed **2026-12-05 UTC** (date in parentheses when different). Status: **fetched** = live page read; **blocked** = bot-wall/challenge; **archive-snapshot** = Wayback; **yt-dlp** = metadata via yt-dlp 2026.07.04.

| # | Source | Status |
|---|---|---|
| 1 | https://www.youtube.com/@jtfollowsjc | fetched (subs, description, channel header) |
| 2 | https://www.youtube.com/@jtfollowsjc (yt-dlp flat playlist, 40 videos) | yt-dlp (view-count distribution) |
| 3 | https://www.patreon.com/JT_Follows_JC | fetched (Next.js payload: tiers, campaign 12340780, published 2025-03-05) |
| 4 | https://www.patreon.com/api/campaigns/JT_Follows_JC?include=creator | blocked (404) |
| 5 | https://jtfollowsjc.com/ (+ /mens-shirts, /womens-shirts, /hats) | fetched (prices) |
| 6 | https://jtfollowsjc.com/members-only/ | blocked (404; homepage button = dead `#`) |
| 7 | https://t.me/jtfollowjc | fetched (974 subscribers) |
| 8 | https://t.me/jtsmixtape | fetched (441 members, 22 online) |
| 9 | https://echoesoftruthnetwork.com/ (+ /join, /coaching, /about) | fetched (JSON-LD: founders, tiers, Stripe/Calendly endpoints; no prices) |
| 10 | https://buy.stripe.com/6oUcMYeWs12zgnl8105EY00 | fetched (JS shell, no price) |
| 11 | https://buy.stripe.com/28EaEQ4hO4eLc753KK5EY01 | fetched (JS shell, no price) |
| 12 | https://calendly.com/echoesoftruthnetwork/stewardship-coaching-discovery-call | fetched (discovery-call booking, no price) |
| 13 | web.archive.org/cdx (echoesoftruthnetwork.com) | archive-snapshot (none exist) |
| 14 | https://modernrootslife.com/ + /products.json | fetched (96 products, $4.77–$199.77) |
| 15 | https://modernrootslife.com/jtfollowsjc | fetched (standard homepage; no JT-specific catalog) |
| 16 | https://modernrootslife.com/pages/coaching-calls | fetched ("Free consult with Josh") |
| 17 | https://modernrootslife.com/pages/subscriber-squad | blocked (Cloudflare) |
| 18 | https://www.shopmmca.com/shop/p/jt-follows-jc-hat | fetched (JSON-LD: $30.99; "Joe Telford") |
| 19 | https://linktr.ee/jtfollowsjc | fetched (all socials incl. facebook.com/joe.telford) |
| 20 | https://rumble.com/user/jtfollowsjc | fetched (3.86K followers, verified) |
| 21 | https://www.tiktok.com/@jt_follows_jc | fetched (106,300 followers) |
| 22 | https://www.instagram.com/jtfollowsjc | blocked (JS wall, no counts) |
| 23 | https://x.com/jtfollowsjc | blocked (JS wall, no counts) |
| 24 | https://www.youtube.com/@uconspiracy | fetched (11K subs, 20,605 displayed total views, description) |
| 25 | https://www.youtube.com/@uconspiracy (yt-dlp flat playlist) | yt-dlp (496 videos; per-video view counts) |
| 26 | https://www.youtube.com/watch?v=j-Y2aaOh-i8 (yt-dlp) | yt-dlp (Vol II promotion; 9,163 views, 2026-12-04) |
| 27 | https://www.youtube.com/watch?v=liFE_yXvzRo (yt-dlp) | yt-dlp (90,945 views; Audible link B0FJBLNW3F) |
| 28 | https://www.youtube.com/watch?v=0vBkMfet2PU (yt-dlp) | yt-dlp (95,832 views) |
| 29 | https://www.youtube.com/watch?v=TP2Qx19px6k (yt-dlp) | yt-dlp (40,288 views) |
| 30 | https://shorturl.at/7HKtA | fetched (redirects to Amazon B0D8FPB89G) |
| 31 | https://www.amazon.com/dp/B0D8FPB89G | blocked (bot-check) |
| 32 | https://www.amazon.com/dp/B0FJBLNW3F | blocked (bot-check) |
| 33 | https://rumble.com/user/UnderstandingConspiracy | fetched (1.68K followers; user ID 171352178) |
| 34 | https://rumble.com/user/ucon | fetched (exists; no follower data; identity unconfirmed) |
| 35 | https://rumble.com/user/uconspiracy, /PaulStobbs, /paulstobbs | blocked (404) |
| 36 | https://web.archive.org/cdx (rumble.com/user/UnderstandingConspiracy) | archive-snapshot (none) |
| 37 | https://www.youtube.com/@VarValley | fetched (887 subs; 28 header / 12 yt-dlp) |
| 38 | https://www.youtube.com/feeds/videos.xml?channel_id=UCO7OI7ihPc4AqDnfIMOVFXQ | fetched (last upload 2026-05-29) |
| 39 | https://www.youtube.com/@History-Valley | fetched (54.1K subs; 665 videos) |
| 40 | https://www.youtube.com/feeds/videos.xml?channel_id=UC4yzcsaYuPJfPymf2arGCng | fetched (2–4 uploads/day, Dec 2026) |
| 41 | https://www.patreon.com/HistoryValley | fetched (published 2021-03-03; 9 tiers $0–$300) |
| 42 | https://www.youtube.com/watch?v=9QgGEhsGfN8 (yt-dlp) | yt-dlp (4,581 views; Discord + Patreon + sponsor-book links) |
| 43 | https://www.youtube.com/@demonerasers | fetched (66.5K subs, 225 videos) |
| 44 | https://www.youtube.com/watch?v=9rhuFgedhbI (yt-dlp) | yt-dlp (19,774 views) |
| 45 | https://www.youtube.com/@AlphaTalkz | fetched (42.1K subs) |
| 46 | https://www.youtube.com/watch?v=J4YnsV19Vbw (yt-dlp) | yt-dlp (1,659 views; patreon.com/AlphaTalkz98 link) |
| 47 | https://www.patreon.com/AlphaTalkz98 | fetched (published 2022-01-10; $3/$10/$20) |
| 48 | https://www.youtube.com/@JasonJack | fetched (35.4K subs, 417 videos; book in description) |
| 49 | https://www.youtube.com/watch?v=m0TeltnRvHQ (yt-dlp) | yt-dlp (18,703 views) |
| 50 | https://www.youtube.com/@TuneThyHeart | fetched (8.44K subs, 85 videos; Cash App $TuneThyHeart + PayPal) |
| 51 | https://www.youtube.com/feeds/videos.xml?channel_id=UCl9ZhdU7fKZLQOodaXLvpYA | fetched (Afterglow Ep. 51, 2026-12-05) |
| 52 | https://www.youtube.com/@templemaintenancejosh | fetched (3.81K subs, 143 videos; "manufacture all of our own supplements") |
| 53 | https://www.youtube.com/feeds/videos.xml?channel_id=UCfNQ8T0HXEcJeKtC6tZ3k8w | fetched (184 views on recent upload) |
| 54 | https://www.bing.com/search?q=%22Josh+Trux%22 | fetched (no match) |
| 55 | https://www.bing.com/search (EoT pricing / ucon rumble queries) | fetched (no third-party price data; ucon-rumble query returned irrelevant results) |

### Cross-references (2026-12-04, in dossier)
- `raw/research_web_notes.md` — GoFundMe £12,758/177; ASIN B0D8FPB89G; Heinsohn lineage; no-mainstream-coverage check.
- `03-creators.md` — corpus-verified claims (Mixtape = premium Telegram, 12 mentions; MRL "Josh Trux" on-air usage; EoT tier descriptions; "5 videos" and Rumble-404 records superseded by this file).
