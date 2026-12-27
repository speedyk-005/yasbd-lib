---
title: 'yasbd-lib: A Pure-Python, Rule-Based Multilingual Sentence Boundary Detector with Native Span Tracking'
tags:
  - Python
  - NLP
  - sentence boundary detection
  - tokenization
  - multilingual
authors:
  - name: Shouby Saint-Jean
    affiliation: 1
    corresponding: true
affiliations:
  - index: 1
    name: Independent
date: 26 December 2026
bibliography: paper.bib
---

# Summary

Sentence boundary detection splits raw text into sentences. Search, translation, summarization, and readability tools all depend on it. Abbreviations like `Dr.` or `U.S.A.`, decimals, URLs, emojis, line breaks, and non-Latin quotation marks break naive period splitting. `yasbd-lib` (v1.1.1) is a Python library that finds sentence boundaries without rewriting the input string. Character positions stay aligned across 39 built-in language profiles, and callers can wire in external language packs and hooks.

# Statement of need

Downstream NLP pipelines and corpus builders need reliable sentence spans, and existing segmenters make you trade off span fidelity, customization, or maintenance. Mask-and-restore tools complicate offset recovery. Statistical or compiled packages often struggle with domain punctuation, custom abbreviation tables, or low-resource locales unless you retrain them. `yasbd-lib` fits researchers and engineers who want deterministic, auditable segmentation in pure Python with `(i, j)` spans, 39 frozen built-in languages, `external_lang_packs`, and post-processing hooks. Release `v1.1.1` (snapshot `060a18f`, MPL-2.0) is archived as Draft 1.0 on Zenodo with SHA-256 `7e843b3f6f2564abfcfeef30923aca3530a5caf42aa63b46fa50e959f41e83df`.

# State of the field

Existing SBD tools fall into three rough buckets: mutating mask pipelines, statistical or heuristic segmenters, and offset-based rule engines.

* `pysbd` [@sadvilkar2020pysbd] masks punctuation before splitting and needs span reconstruction; maintenance has slowed and rule changes are limited.
* `sentencex` [@sentencex] wraps a Rust core in Python and splits conservatively across roughly 300 languages.
* `BlingFire` [@blingfire] uses a C++ finite-state machine for speed.
* `nupunkt` [@nupunkt] is a zero-dependency pure-Python Punkt segmenter.
* `sentsplit` [@sentsplit] pairs a CRF with regex heuristics, `sentence-splitter` [@sentencesplitter] implements the Europarl splitter (archived in 2025), and `spaCy-sentencizer` [@spacy] marks token-level boundaries.

`yasbd-lib` is built [@yasbdlib] as a two-pass offset engine with explicit rule sets (`TERMINATORS`, `TITLE_ABBRVS`, `CORP_ENTITY_ABBRVS`, `INLINE_ONLY_ABBRVS`, `COMMON_SENT_STARTERS`, `REFERENCE_ABBRVS`, `NAMES_WITH_EXCLAMATION`, `DOTTED_GEOPOL_ABBRVS`, `SECTION_MARKERS`, `DATE_ABBRVS`, `POST_QUOTATIVE_PARTICLES`, and `REPORTING_WORDS`) and 39 frozen languages, rather than wrapping a mutating pipeline or keeping a fork of an archived tool alive.

# Software design

Given an immutable string $S$ of length $n$, `yasbd-lib` computes half-open spans $(i, j)$ in two passes without modifying $S$. Pass 1 scans linearly for candidate terminators and delimiters while bounding long runs of repeated punctuation, whitespace, or brackets. Pass 2 checks preceding tokens, trailing whitespace and casing, quote or bracket nesting, and abbreviation tables to drop false splits.

Language profiles (`IdRules`, `ViRules`, and the rest of the 39 built-in sets) come from real text corpora, web research such as Wikipedia and style guides, spaCy sentencizer exceptions, abbreviation lists from `pysbd` and other SBD tools, and AI only as a helper. Candidate abbreviations are grouped by category (`TITLE_ABBRVS`, `REFERENCE_ABBRVS`, and so on), deduplicated against the base `Rules` class, tested on sample sentences, and run against the full test suite to catch regressions.

The core is frozen at 39 languages and pushed extra locales to `yasbd-auxlang` and `yasbd-union`. Keeping optional features off eager imports and exposing hooks and adapters also cuts down on surprise coupling.

# Research impact statement

On the v1.1.1 benchmark suite (`060a18f`), `yasbd-lib` gets 99.1% exact match (111/112, 100.0% precision, 99.5% recall, 99.7% F1) on the 112-case English golden set, beating `pysbd` (79.5% exact match, 91.1% F1). GENIA 3.02 (2,000 abstracts, 16,484 gold sentences) tells a slightly more nuanced story: `yasbd-lib` leads boundary F1 at 99.4% (91.7% exact match), while `sentencex` edges it on exact match at 92.3% (99.0% F1). Across ten multilingual and domain suites (French, Japanese, Polish, Spanish, Greek, Haitian Creole, chat logs, emojis, newlines), it keeps quotes, abbreviations, and layout cues intact.

: Accuracy across the 112-case English golden suite and the 2,000-abstract GENIA 3.02 biomedical benchmark.

+-------------------+-------------------+------------+-------------------+------------+
| Library           | Golden Exact      | Golden F1  | GENIA Exact       | GENIA F1   |
|                   | Match             |            | Match             |            |
+:==================+:=================:+:==========:+:=================:+:==========:+
| yasbd-lib         | 99.1% (111/112)   | 99.7%      | 91.7% (1834/2000) | 99.4%      |
+-------------------+-------------------+------------+-------------------+------------+
| pysbd             | 79.5% (89/112)    | 91.1%      | 89.5% (1790/2000) | 98.8%      |
+-------------------+-------------------+------------+-------------------+------------+
| sentencex         | 77.7% (87/112)    | 89.0%      | 92.3% (1847/2000) | 99.0%      |
+-------------------+-------------------+------------+-------------------+------------+
| blingfire         | 78.6% (88/112)    | 88.0%      | 91.0% (1820/2000) | 99.3%      |
+-------------------+-------------------+------------+-------------------+------------+
| nupunkt           | 74.1% (83/112)    | 87.9%      | 87.2% (1744/2000) | 99.0%      |
+-------------------+-------------------+------------+-------------------+------------+
| sentsplit         | 64.3% (72/112)    | 85.9%      | 70.7% (1413/2000) | 96.7%      |
+-------------------+-------------------+------------+-------------------+------------+
| sentence-splitter | 61.6% (69/112)    | 82.6%      | 88.5% (1770/2000) | 99.1%      |
+-------------------+-------------------+------------+-------------------+------------+
| spaCy-sentencizer | 51.8% (58/112)    | 79.7%      | 80.3% (1607/2000) | 96.8%      |
+-------------------+-------------------+------------+-------------------+------------+

Latency on warm runs of *The Adventures of Sherlock Holmes* drops to 1,538.9 ms versus 15,155.3 ms for `pysbd`, though `sentencex`, `blingfire`, and `nupunkt` still win on raw throughput.

: Cold and warm latency (ms) and sentence counts on full-book benchmarks.

+-------------------+-------------+------------+--------------+---------------+--------------+----------------+
| Library           | Alice Cold  | Alice Warm | Alice Sents  | Sherlock Cold | Sherlock Warm| Sherlock Sents |
|                   | (ms)        | (ms)       |              | (ms)          | (ms)         |                |
+:==================+:===========:+:==========:+:============:+:=============:+:============:+:==============:+
| sentencex         | 4.7         | 2.7        | 2047         | 17.9          | 23.9         | 7203           |
+-------------------+-------------+------------+--------------+---------------+--------------+----------------+
| blingfire         | 14.0        | 9.6        | 1122         | 44.1          | 44.2         | 5185           |
+-------------------+-------------+------------+--------------+---------------+--------------+----------------+
| nupunkt           | 44.1        | 8.4        | 1368         | 166.6         | 44.6         | 6605           |
+-------------------+-------------+------------+--------------+---------------+--------------+----------------+
| yasbd-lib         | 385.4       | 351.0      | 1582         | 1373.8        | 1538.9       | 5983           |
+-------------------+-------------+------------+--------------+---------------+--------------+----------------+
| spaCy-sentencizer | 573.9       | 302.3      | 1635         | 2245.7        | 1124.0       | 6900           |
+-------------------+-------------+------------+--------------+---------------+--------------+----------------+
| sentence-splitter | 453.4       | 408.0      | 3930         | 8819.9        | 9184.0       | 16269          |
+-------------------+-------------+------------+--------------+---------------+--------------+----------------+
| pysbd             | 1370.6      | 1381.0     | 3362         | 15024.1       | 15155.3      | 14501          |
+-------------------+-------------+------------+--------------+---------------+--------------+----------------+
| sentsplit         | 1441.2      | 1640.7     | 4000         | 8414.2        | 7819.4       | 15961          |
+-------------------+-------------+------------+--------------+---------------+--------------+----------------+

The benchmark suite at https://github.com/speedyk-005/yasbd-lib/tree/060a18f/benchmarks backs up the accuracy and timing tables above. It covers the 112-case English golden set, GENIA 3.02 abstracts, ten multilingual and domain suites, and warm and cold runs on *Alice's Adventures in Wonderland* and *The Adventures of Sherlock Holmes*. Because warm latency depends on hardware and runtime setup, reviewers can re-run the scripts directly against `v1.1.1` rather than relying on a single machine profile.

# AI usage disclosure

Coding agents and generative AI helped with parts of the code, tests, docs, and draft text. A human author reviewed, edited, and checked the outputs, benchmarks, and design choices, and takes full responsibility for the software and paper.

# Acknowledgements

Thanks to the human contributors, testers, and maintainers who opened issues, reviewed pull requests, and helped harden the v1.x releases. No external financial sponsorship supported this work.

# References
