---
title: 'yasbd-lib: A Pure-Python, Rule-Based Multilingual Sentence Boundary Detector'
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
* `sentsplit` pairs a CRF with regex heuristics, `sentence-splitter` [@sentencesplitter] implements the Europarl splitter (archived in 2025), and `spaCy-sentencizer` [@spacy] marks token-level boundaries.

We built `yasbd-lib` [@yasbdlib] as a two-pass offset engine with explicit rule sets (`TERMINATORS`, `TITLE_ABBRVS`, `CORP_ENTITY_ABBRVS`, `INLINE_ONLY_ABBRVS`, `COMMON_SENT_STARTERS`, `REFERENCE_ABBRVS`, `NAMES_WITH_EXCLAMATION`, `DOTTED_GEOPOL_ABBRVS`, `SECTION_MARKERS`, `DATE_ABBRVS`, `POST_QUOTATIVE_PARTICLES`, and `REPORTING_WORDS`) and 39 frozen languages, rather than wrapping a mutating pipeline or keeping a fork of an archived tool alive.

# Software design

Given an immutable string $S$ of length $n$, `yasbd-lib` computes half-open spans $(i, j)$ in two passes without modifying $S$. Pass 1 scans linearly for candidate terminators and delimiters while bounding long runs of repeated punctuation, whitespace, or brackets. Pass 2 checks preceding tokens, trailing whitespace and casing, quote or bracket nesting, and abbreviation tables to drop false splits.

Language profiles extend shared base sets via unions or define standalone sets for scripts with weak or missing casing. We froze the core at 39 languages and pushed extra locales to `yasbd-auxlang` and `yasbd-union`. Keeping optional features off eager imports and exposing hooks and adapters also cuts down on surprise coupling.

Language profiles (`IdRules`, `ViRules`, and the rest of the 39 built-in sets) come from real text corpora, web research such as Wikipedia and style guides, spaCy sentencizer exceptions, abbreviation lists from `pysbd` and other SBD tools, and AI only as a helper. Candidate abbreviations are grouped by category (`TITLE_ABBRVS`, `REFERENCE_ABBRVS`, and so on), deduplicated against the base `Rules` class, tested on sample sentences, and run against the full test suite to catch regressions.

# Research impact statement

On the v1.1.1 benchmark suite (`060a18f`), `yasbd-lib` gets 99.1% exact match (111/112, 100.0% precision, 99.5% recall, 99.7% F1) on the 112-case English golden set, beating `pysbd` (79.5% exact match, 91.1% F1). GENIA 3.02 (2,000 abstracts, 16,484 gold sentences) tells a slightly more nuanced story: `yasbd-lib` leads boundary F1 at 99.4% (91.7% exact match), while `sentencex` edges it on exact match at 92.3% (99.0% F1). Across ten multilingual and domain suites (French, Japanese, Polish, Spanish, Greek, Haitian Creole, chat logs, emojis, newlines), it keeps quotes, abbreviations, and layout cues intact. Latency on warm runs of *The Adventures of Sherlock Holmes* drops to 1,538.9 ms versus 15,155.3 ms for `pysbd`, though `sentencex`, `blingfire`, and `nupunkt` still win on raw throughput. On GitHub and PyPI, the repo has 31 releases, 97% test coverage, CI and linting, and external adoption.

# AI usage disclosure

Coding agents and generative AI helped with parts of the code, tests, docs, and draft text. A human author reviewed, edited, and checked the outputs, benchmarks, and design choices, and takes full responsibility for the software and paper.

# Acknowledgements

Thanks to the human contributors, testers, and maintainers who opened issues, reviewed pull requests, and helped harden the v1.x releases. No external financial sponsorship supported this work.

# References
