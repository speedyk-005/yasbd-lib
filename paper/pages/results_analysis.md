# 5. Results & Analysis

Across the 112-case English golden benchmark, the GENIA biomedical benchmark, full-book throughput runs, and eight multilingual/domain stress suites, `yasbd-lib` prioritizes boundary fidelity and clean span/text preservation over raw C++ or Rust throughput. On the golden benchmark, it ranks first with 111/112 passed (99.1%), 100.0% precision, 99.5% recall, and 99.7% F1, outperforming the next-closest baseline (`pysbd` at 89/112, 91.1% F1) by +22 cases.

## 5.1 Golden Benchmark and Remaining Error Mode

`yasbd-lib`'s single failure on the golden suite is a lowercased-starter test beginning `Have you heard of the new library.`, the same lowercased-continuation pattern visible in the chat-log trace (where sentence 16 splits on a lowercase start). Zero false positives on the boundary check indicates that the two-pass offset engine is conservative on spurious period splits, while the lone recall gap reflects a deliberate reluctance to infer sentence breaks without strong orthographic or structural cues.

## 5.2 GENIA Biomedical Corpus

On the 2,000 GENIA abstracts (16,484 gold sentences), strict exact-match ordering differs from boundary-level ordering. `sentencex` leads exact match at 1847/2000 (92.3%), ahead of `yasbd` at 1834/2000 (91.7%), yet `yasbd` leads boundary F1 at 99.4% and recall at 99.0% (precision 99.7%, tied with `blingfire`). Its confusion counts (TP 16,323, FP 51, FN 161) show the same conservative profile as on the golden suite: fewer false positives than `sentencex` (136 FP, 185 FN) and `pysbd` (207 FP, 192 FN), with the exact-match gap concentrated in a small number of full-document mismatches rather than widespread boundary shifts. Lower-resource or heavier heuristic baselines trail in this domain as well: `spacy-sentencizer` reaches 80.3% exact match (391 FP, 663 FN), and `sentsplit` reaches 70.7% (633 FP, 458 FN).

## 5.3 Throughput vs. Boundary Fidelity Trade-Off

Warm timings separate the evaluated tools into three practical regimes:

| Regime | Libraries | Observed Behavior |
| :--- | :--- | :--- |
| **Sub-50 ms compiled / statistical** | `sentencex`, `blingfire`, `nupunkt` | Fastest warm runs on books (2.7–44.6 ms) and snippets, but trade off quote attachment, CJK terminators, or compound abbreviations. |
| **Mid-tier pure-Python / pipeline** | `yasbd`, `spaCy-sentencizer` | `yasbd` runs in 351.0 ms warm on *Alice* and 1,538.9 ms on *Sherlock* (comparable to `spaCy-sentencizer`'s 302.3 ms and 1,124.0 ms) while maintaining top-1 accuracy across all 10 stress suites. |
| **Slowest transformation / CRF** | `sentence-splitter`, `pysbd`, `sentsplit` | Highest book latencies (up to 15,155.3 ms warm for `pysbd` on *Sherlock*) alongside recurring newline-splitting or abbreviation fragmentation. |

Notably, the "11× faster" framing from earlier notes does not hold uniformly against all baselines on *Sherlock*: while `yasbd` is roughly 10× faster in warm latency than `pysbd` (1,538.9 ms vs. 15,155.3 ms), it is slower than `blingfire` (44.2 ms), `nupunkt` (44.6 ms), and `sentencex` (23.9 ms). Keeping that comparison scoped to `pysbd` avoids overstating speed claims.

## 5.4 Cross-Lingual and Structural Failure Modes

* **Compound abbreviations & citations:** `yasbd` preserves French (`c.-à-d.`, `m.-à-j.`, `R.-V.`, `av.-j.-c.`), Spanish (`p. ej.`, `Cía.`, `Asoc.`), Polish (`godz.`, `tj.`, `ul.`, `m.in.`), Greek (`π.μ.`, `κ.`, `χλμ.`), and academic markers (`Fig. 3`, `Sec. 4.1`, `Eq. (2)`). By contrast, `pysbd` and `sentencex` frequently fragment dotted/hyphenated abbreviations, and `spaCy-sentencizer` splits on most technical abbreviations.
* **Quotes & non-Latin scripts:** In Japanese, `yasbd` keeps `U+300C...U+FF1F` intact (24 sentences), whereas `blingfire` and `pysbd` split inside quotes/attributions and `nupunkt`, `sentsplit`, and `sentence-splitter` largely fail to segment on `U+3002`/`U+FF1F`. In Spanish, `nupunkt` splits inside `«...»`.
* **Layout & informal text:** On newline-wrapped prose, `yasbd` and `nupunkt` keep all 7 sentences intact, whereas `pysbd`, `sentsplit`, and `sentence-splitter` split on every `\n` (14 segments). On chat logs, `blingfire` collapses the entire input into 1 sentence, while `spaCy-sentencizer` (46) and `nupunkt` (40) over-segment heavily compared to `yasbd` (17).
* **Emoji attachment:** `yasbd` keeps reaction emojis attached to the preceding sentence (6 segments), whereas `pysbd`, `sentencex`, `nupunkt`, and `spaCy-sentencizer` detach them onto the following sentence.

## 5.5 Limitations and Threats to Validity

The stress suites are small, curated snippets rather than large annotated treebanks, so sentence counts serve as qualitative diagnostics rather than statistical significance tests. Hardware also differs between snippet/golden runs (Chromebook Celeron N4020) and book runs (GCE), and external pack coverage (`yasbd-auxlang`, `yasbd-union`) is outside the v1.1.1 core measurements.
