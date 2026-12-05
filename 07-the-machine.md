# 07 — The Machine: How the Preterist Content Machine Works

> This file documents the *machine*, not the claims. The claims are in [`01-core-theory.md`](01-core-theory.md); the people in [`03-creators.md`](03-creators.md); the theology in [`04-preterism.md`](04-preterism.md); the rebuttals in [`05-assessment.md`](05-assessment.md); the rhetoric in [`06-claims-and-rhetoric.md`](06-claims-and-rhetoric.md). This file answers a different question: **what does the preterist content industry look like when you open the hood?** The specimen set is the five repositories found by a GitHub search for "preterist" (mined 2026-12-04/05; working notes in `raw/research_repo-*.md`).

## 1. The five layers of the machine

The repositories, taken together, map cleanly onto a five-layer content pipeline. Each layer has a specimen:

| Layer | Function | Specimen (GitHub repo) | State |
|---|---|---|---|
| **Onboarding** | Turn a curious viewer into a believer in the *category* ("preterism") | `Preterist-Central` — one Tailwind page, "Understanding Preterism — A Biblical Perspective" (Types, Key Scriptures, Resources) | Live, generic, zero scholarly content |
| **Argumentation** | Produce the *arguments* at scale | `dan3-website` — 674 files: 36 "studies" + 399 evidence items on the day-year principle and the AD 70 question | **LLM-generated**, uncited (§4) |
| **Exegesis** | Produce verse-level AD 70 glosses as data | `thepreterist/preteristcomentedbible` — the whole KJV as **67 verse-JSON files (66 book files + a Books.json index), 31,102 verses**, a Vue/Vite + Vuetify viewer, a Go server stub | **An empty template** — 0 comments written (§2) |
| **Sourcing** | Attach primary sources to the claims | `The-Preterist-Perspective` — annotations of Eusebius, Josephus, Tacitus for the AD 70 case | Real sources, broken citations (§3) |
| **Amplification** | Move the audience | The video tier — JT, ucon, JasonJack (see [`03-creators.md`](03-creators.md), [`06-claims-and-rhetoric.md`](06-claims-and-rhetoric.md)) | The layer that actually works |

The first four layers are *infrastructure*. None of them, on its own, reaches an audience. The video tier is the distribution edge; the repos are the content factory feeding it. The useful consequence for this dossier: **the machine's output is separable from the machine's claims.** You can grade the factory (this file) without endorsing a single part it produced.

## 2. The commented Bible: a machine without content

`preteristcomentedbible` is the cleanest specimen of what the movement's *output form* looks like — and of where the content is missing.

**What it is:**
- The complete KJV machine-readable: **67 verse-JSON files (66 book files + a Books.json index), 31,102 verses**, each verse a JSON object with exactly two fields — `verse` and `text`.
- A reader app: Vue 3 + Vite + Vuetify (`views/`), plus a `server.go` stub — i.e., the project is designed as a *service* (Bible data + commentary API), not a document.
- The README, in the project's own words: *"The commented Preterist Bible, aims to provide a space for commentaries on the preterist perspective. Note: There is a typo in the repository name, but this will not be part of the final product."*

**What it is not:**
- **Zero commentary exists.** A full scan of all 31,102 verse objects finds no comment, note, gloss, or annotation field anywhere. The template is built; the exegesis was never written.

**What it reveals:**
1. **The form of the movement's product is verse-level glossing shipped as a dataset.** The unit of preterist content is not a book or a sermon — it is a JSON verse with an attached AD 70 interpretation. That form is what the machine is built to pour.
2. **The machine is built before the content.** Infrastructure (schema, viewer, server) is upstream of theology. The exegesis is a fill-in-the-blank: the 31,102 slots are pre-allocated, waiting for glosses.
3. **One specimen of the pipeline runs dry.** Onboarding pages ship, argument corpora ship (LLM-generated), the annotation engine ships empty. The *shape* of the output is consistent even where the substance is absent.

For the ledger: this repository supports no claim in the dossier. It is an *artifact* — evidence of how the industry packages exegesis — and it is cited as one here and nowhere else.

## 3. Map, not source: the sourcing layer

`The-Preterist-Perspective` is the one repo where the machine touches primary sources. The 2026-12-05 verification pass (`raw/verification-preterist-sources.md`, logged in `SOURCE_LOG.md`) found:

- **The sources are real; the citations are not.** Eusebius HE 3.5 (the Pella flight) and Josephus WJ 5.393–395 (the famine) verified against public-domain texts (SPCK 1927 ed., Whiston 1792 ed.). Tacitus: H 5.5 exists and is the customs passage (the repo's "sinister and abominable" paraphrases the Latin *sinistra foeda*), but the repo's "the Jews fought with the utmost desperation (5.10)" matches nothing in the verified texts (standard 5.10 is the Gessius Florus outbreak) — **unverified, flagged**. "Titus refused the title 'conqueror' (Tacitus 5.10)" is not in Tacitus Book V at all — the refusal of the title *victor* belongs to **Suetonius, *Vespasian* 8.4** (and Tacitus 2.89.4 for the 69 civil war). "Sinister and abominable" is a paraphrase, not a quotation. The "5.395" numbering is the 1609 edition's, not the modern one.

**The method this yields:** treat these repositories as **maps** (where the claims live, which passages the movement leans on) and never as **sources** (what the passages say). The dossier quotes the *primary sources*, with the corrections applied; the repos are cited for the map. The sourcing quality is, in short, "the Wikipedia tier of preterism" — real facts, broken references.

## 4. The argumentation layer: LLM-generated

`dan3-website` (674 files) is a 2026 comparative corpus: 36 "studies" (the repo's own counts disagree — 31–39 depending on which page you read) and 399 evidence items covering the day-year principle and the AD 70 question. It is **LLM-generated and uncited** — it is a *map of the debate*, not a participant in it.

Its one useful property for the dossier is **independence**: its catalog of objections to the day-year principle mirrors, item for item, the dossier's own 1,260-days/1776 variant analysis ([`04-preterism.md`](04-preterism.md) Part 2; `06` C12). Two independent derivations, the same objections. That is a sanity check on the assessment, not a citation — and the dossier says so explicitly (see the source note in [`04-preterism.md`](04-preterism.md)).

## 5. The pipeline: from respectable preterism to the feed

The five layers show *how* the content is made. The final observation is *where it comes from*. The pipeline has a respectable upstream:

1. **The respectable tier** produces citable AD 70 scholarship: Wright (1994) — "Babylon the Great" is Jerusalem, not Rome; the AD 70 reading "cut[s] off all the spurious legitimation" for Christian anti-semitism ([`04-preterism.md`](04-preterism.md) §1.5).
2. **The aggregation tier** collects it: the Wikipedia "Preterism" article's reference list (Wright's chapter, the 666 literature, the early preterist texts) — a ready-made syllabus, half of it paywalled or dead-linked.
3. **The machine tier** (this file) repackages it: the repos' annotations attach Wright-level claims to Josephus and Tacitus; the LLM corpus turns the day-year debate into 399 items; the empty template allocates 31,102 slots for verse-level glossing.
4. **The amplification tier** delivers it: the video tier (JasonJack's "The Biblical Case for the 1st Century Return of Christ," JT, ucon) states the *full* preterist position as a standalone case — with no citation trail visible to the viewer.

The seam between tiers 1 and 4 is invisible to the audience. A viewer who meets "the AD 70 doctrine" in a 2025 YouTube video encounters, in compressed form, a 1994 Oxford chapter, a 17th-century anti-chiliast argument, and a 2026 LLM corpus — with the provenance stripped at every handoff. That is the machine's central trick, and it is why this dossier grades the *claims* ([`05-assessment.md`](05-assessment.md)) and the *machine* (this file) separately.
