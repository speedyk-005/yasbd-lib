# 6. Discussion

[Image: boundary_detection.png]

The benchmarks and engineering notes point to a clear structural trade-off in sentence boundary detection: **span and rule fidelity** versus **raw throughput and maintenance cost**.

## 6.1 Predictable Alignment vs. Mutation and Heuristics

Mutating mask-and-restore pipelines such as `pysbd` alter text mid-flight with placeholder tokens, which complicates character-span recovery and leaves legacy regex rules vulnerable to catastrophic backtracking or unmerged edge cases [1, 9]. Conversely, minimal rule components like `spaCy-sentencizer` trade away context disambiguation for speed, leaving abbreviation handling dependent on tokenizer exceptions that vary across languages and can still fragment initials or compound forms [13].

Pairing an immutable two-pass offset scan with explicit lexical tables makes boundary decisions auditable and avoids span-reconstruction overhead [2, 6]. At the same time, rule-based heuristics are only as good as their lexical scope: Targeted fixes, such as expanding organizational noun guards for `U.S.` or corporate/honorific suffixes, prevent false splits without resorting to blanket suppression, whereas unguarded assumptions (like lowercased continuations or missing boundary cues) remain visible in error traces [2, 4].

## 6.2 Dependency Trim, API Stability, and Maintenance

A practical lesson from the `yasbd-lib` v1.x trajectory is that **runtime footprint and API isolation** matter as much as segmentation rules [2, 19]. Moving optional capabilities (such as auto-detection) off the eager import path, replacing heavier cleaning steps with lighter stdlib logic, and scoping registries to detector instances reduce surprise coupling in production pipelines [2, 19]. Freezing the built-in set at 39 languages while routing new locales through external packs (`yasbd-auxlang`, `yasbd-union`) bounds long-term maintenance debt, even though it shifts curation and compatibility testing to pack maintainers [2, 4, 19].

## 6.3 Threats to Validity and Scope

* **Benchmark granularity:** The multilingual stress suites are compact diagnostic snippets rather than large annotated treebanks, so they surface failure modes rather than establish statistical significance.
* **Environment asymmetry:** Snippet/golden runs and full-book timing runs used different hardware profiles, and warm timings should be read relative to each baseline's execution model rather than as a single universal speedup.
* **Unmeasured extensions:** External language packs and hook-based post-processing widen applicability, but their accuracy and overhead lie outside the core v1.1.1 measurements [2, 4, 19].
