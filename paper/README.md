# Paper: Advancing Multilingual Sentence Boundary Detection — A Rule-Based Approach

_Work in progress — first draft, targeting 8-page conference submission_

---

## [Image: yasbd_logo.png] <!-- Title page illustration -->

# Advancing Multilingual Sentence Boundary Detection: A Rule-Based Approach

**yasbd-lib 1.1.1** · Pure Python · Multilingual SBD · 99.1% accuracy on 112 edge cases

*Shouby Saint-Jean · Online: @speedyk-005 / @speedk4011 · GitHub: speedyk-005/yasbd-lib*

---

### Abstract (placeholder: 0.5 page)

[Image: bench_figure_accuracy.png]

> **Abstract placeholder:** Yasbd-lib is a rule-based multilingual sentence boundary detector delivering 99.1% accuracy (111/112 edge cases) with zero false positives, competitive warm timings (~11× faster than pysbd), and a two-pass pointer-engine architecture that systematically handles abbreviations, CJK quotes, Roman numerals, and chat‑log punctuation across 39 core languages.

---

### 1. Introduction (1 page)

[Image: flowchart_two_pass_architecture.png]

**1.1 Problem statement** — Sentence boundary detection (SBD) is a foundational NLP step; details like abbreviations, URLs, and quotes trip up naive splitters.

**1.2 yasbd-lib's approach** — Rule‑based, two‑pass pointer engine with 150+ curated abbreviations across 8 semantic categories; 39 frozen core languages + external language packs.

**1.3 Contributions** — (a) 112‑case English golden benchmark with 8‑library comparison; (b) systematic edge‑case handling (Roman numerals, CJK quotes, lowercased starters); (c) ~11× warm‑speed advantage over pysbd.

---

### 2. Related Work (0.5 page)

| Library | Accuracy (112 cases) | Speed (warm) | Approach |
|---|---|---|---|
| **yasbd** | **111/112 (99.1%)** | **~1.5s / ~16s** (Sherlock) | Two‑pass pointer engine + explicit rules |
| pysbd | 89/112 (79.5%) | 16.3s | Transformation pipeline + placeholder tokens |
| sentencex | 87/112 (77.7%) | 3.0ms | Max‑entropy + curated lists |
| nupunkt | 83/112 (74.1%) | 9.0ms | Max‑entropy (Reynar 1997) |
| ... | ... | ... | ... |

[Image: accuracy_comparison_table.png]

---

### 3. Method (1.5 pages)

[Image: two_pass_pointer_engine.png]

**3.1 Two‑pass pointer engine** — Pass 1: aggressive candidate identification; Pass 2: modular filter elimination; returns index pointers, not mutated text.

**3.2 Abbreviation coverage** — 150+ abbreviations across 8 categories: TITLE_ABBRVS, REFERENCE_ABBRVS, INLINE_ONLY_ABBRVS, DATE_ABBRVS, DOTTED_GEOPOL_ABBRVS, TERMINATORS, COMMON_SENT_STARTERS, POST_QUOTATIVE_PARTICLES.

**3.3 Edge‑case handling** — (a) Roman numerals `II.`, `III.`, `XII.` as list markers; (b) CJK back‑to‑back quotes; (c) Lowercased starters (`"I am good. you are too?"`); (d) Emoji attachment; (e) Newline continuation; (f) Chat‑log informal punctuation.

**3.4 Language expansion** — 39 built‑in languages frozen for v1.x; new languages via `external_lang_packs` (e.g., `yasbd-auxlang`, `yasbd-union`).

---

### 4. Experiments (1 page)

[Image: benchmark_sherlock_alice.png]

**4.1 Setup** — 8 libraries (yasbd, pysbd, sentencex, nupunkt, blingfire, sentence‑splitter, sentsplit, spacy‑sentencizer); 112 English edge cases; warm/cold timing on Alice (148k chars) and Sherlock (594k chars).

**4.2 Accuracy results** — yasbd: 111/112 (99.1%), zero false positives; detail per section: Normal text, Complex academic, Newline continuation, Emoji boundaries, Chat Log.

**4.3 Warm timings** — Alice: yasbd 371 ms; Sherlock: yasbd 1.48 s; comparison bar chart.

[Image: warm_timing_bar_chart.png]

---

### 5. Results & Analysis (1 page)

[Image: eleven_section_rankings.png]

**5.1 Section‑by‑section ranking** — yasbd best in 4/5 categories (Normal, Academic, Newline continuation, Emoji); detail per edge‑case type.

**5.2 What yasbd handles well** — Abbreviations (incl. `U.S.`, `Inc.`, `Sr.`), quoted testimony, URLs with query params, emoji attachment, multiline sentences, chat‑log informal punctuation.

**5.2 Comparison to alternatives** — sentencex fastest but noisy; pysbd splits on newlines, detaches emoji; nupunkt strong on legal abbreviations but splits quoted testimony; etc.

---

### 6. Discussion (0.5 page)

[Image: discussion_radar.png]

**6.1 Why the two‑pass approach produces predictable, 0‑mismatch fixes** — Each targeted fix (Roman numerals, CJK quotes, lowercased starters) cleanly improves specific benchmark sections; no statistical generalization uncertainty.

**6.2 Comparison to ML‑based competitors** — The gap is engineering rigor in rule coverage, not rule‑vs‑ML; pysbd/sentencex/nupunkt all have rule‑like components, but yasbd's coverage and organization differ.

**6.3 Maintenance & stability** — v1.0 API locked; 39 core languages frozen; external packs for expansion; no known catastrophic backtracking issues.

---

### 7. Conclusion (0.5 page)

[Image: conclusion_checklist.png]

**7.1 What yasbd IS now** — A rule‑based multilingual SBD with two‑pass pointer engine, 150+ abbreviations, 112‑case 99.1% accuracy, ~11× speed advantage, production‑ready for NLP pipelines.

**7.2 Future work** — Incremental rule improvements via external packs; benchmark expansion to additional languages; optional `ftfy`‑style cleaning step.

---

### References (0.5 page)

[Image: references_badge.svg]

- [yasbd-lib GitHub](https://github.com/speedyk-005/yasbd-lib)
- [Benchmark README](https://github.com/speedyk-005/yasbd-lib/blob/main/benchmarks/README.md)
- [PySBD paper: arXiv:2010.09657]
- [HackerNoon: How yasbd-lib Reached v1.0](https://hackernoon.com/how-yasbd-lib-reached-v10-after-stress-testing-39-languages)
- [Dev: Replacing spaCy's Sentencizer](https://dev.to/speed_k_5/replacing-spacys-sentencizer-with-yasbd-from-554-to-989-accuracy-5f0d)

---

*Compiled December 26, 2026 · v0.1 (first draft)*

---