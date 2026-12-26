# 4. Experiments

![Benchmark performance plot](../../benchmarks/bench.png)

We evaluate `yasbd-lib` v1.1.1 [2, 4] against seven contemporary sentence boundary detection (SBD) libraries: `pysbd` (0.3.4) [1], `sentencex` (1.0.42) [10], `sentsplit` (1.0.8), `nupunkt` (0.8.0) [11], `blingfire` (0.1.8) [8], `sentence-splitter` (1.4) [12], and `spaCy-sentencizer` (3.8.21) [13].

## 4.1 Hardware and Measurement Setup

Edge-case suites and snippet timings were run on an Acer Chromebook (Crostini) with an Intel Celeron N4020 (1.10 GHz) and 2.7 GB RAM, while full-book benchmarks were run on Google Compute Engine (Python 3, 12.7 GB RAM). Both cold and warm wall-clock timings (in milliseconds) are recorded alongside sentence counts, with accuracy treated as the primary criterion [4].

## 4.2 English Golden Benchmark (112 Cases)

The English golden suite expands `pysbd`'s original 48 edge cases [1, 7] to 112 tests in `EN_GOLDEN_DATA.py`, removing biased expectations (such as mid-ellipsis splits) and adding abbreviation chains, contiguous terminators, exclamation-safe words, and academic citations [4, 20]. `Exact Match` checks strict sentence-string equality, whereas `evaluate_segmentation` computes word-level boundary `Precision`, `Recall`, and `F1` using right-justified `0`-padded binary arrays when token counts diverge [4].

| Library | Exact Match | Precision | Recall | F1 |
| :--- | :---: | :---: | :---: | :---: |
| **yasbd** | 111/112 (99.1%) | 100.0% | 99.5% | 99.7% |
| pysbd | 89/112 (79.5%) | 89.7% | 92.6% | 91.1% |
| blingfire | 88/112 (78.6%) | 86.6% | 89.4% | 88.0% |
| sentencex | 87/112 (77.7%) | 87.6% | 90.4% | 89.0% |
| nupunkt | 83/112 (74.1%) | 88.6% | 87.2% | 87.9% |
| sentsplit | 72/112 (64.3%) | 89.6% | 82.4% | 85.9% |
| sentence-splitter | 69/112 (61.6%) | 79.7% | 85.6% | 82.6% |
| spacy-sentencizer | 58/112 (51.8%) | 75.4% | 84.6% | 79.7% |

`yasbd` achieves 111/112 with zero false positives; its single miss is the lowercased-starter example beginning `Have you heard of the new library.` [4]

## 4.3 GENIA Biomedical Benchmark

We additionally evaluate all eight libraries on the GENIA corpus 3.02, which contains 2,000 biomedical abstracts and 16,484 gold sentences [4]. The corpus exercises long noun phrases, biomedical abbreviations, citations, and parentheticals outside the curated edge-case suites. The table reports strict `Exact Match` (`passed/total`) alongside word-level boundary `Precision`, `Recall`, and `F1`.

| Library | Exact Match | Precision | Recall | F1 |
| :--- | :---: | :---: | :---: | :---: |
| sentencex | 1847/2000 (92.3%) | 99.2% | 98.9% | 99.0% |
| **yasbd** | 1834/2000 (91.7%) | **99.7%** | **99.0%** | **99.4%** |
| blingfire | 1820/2000 (91.0%) | 99.7% | 98.9% | 99.3% |
| pysbd | 1790/2000 (89.5%) | 98.7% | 98.8% | 98.8% |
| sentence-splitter | 1770/2000 (88.5%) | 99.6% | 98.6% | 99.1% |
| nupunkt | 1744/2000 (87.2%) | 99.6% | 98.4% | 99.0% |
| spacy-sentencizer | 1607/2000 (80.3%) | 97.6% | 96.0% | 96.8% |
| sentsplit | 1413/2000 (70.7%) | 96.2% | 97.2% | 96.7% |

`sentencex` posts the highest exact-match rate at 92.3%, while `yasbd` leads boundary-level F1 at 99.4% with 99.7% precision and 99.0% recall.

## 4.4 Full-Book Throughput

We measure cold and warm latency on *Alice in Wonderland* (144,696 chars) and *The Adventures of Sherlock Holmes* (593,911 chars), totaling ~4 min 30 sec across all eight segmenters and both books [4].

| Library | Alice Cold (ms) | Alice Warm (ms) | Alice Sents | Sherlock Cold (ms) | Sherlock Warm (ms) | Sherlock Sents |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| blingfire | 14.0 | 9.6 | 1122 | 44.1 | 44.2 | 5185 |
| nupunkt | 44.1 | 8.4 | 1368 | 166.6 | 44.6 | 6605 |
| pysbd | 1370.6 | 1381.0 | 3362 | 15024.1 | 15155.3 | 14501 |
| sentence-splitter | 453.4 | 408.0 | 3930 | 8819.9 | 9184.0 | 16269 |
| sentencex | 4.7 | 2.7 | 2047 | 17.9 | 23.9 | 7203 |
| sentsplit | 1441.2 | 1640.7 | 4000 | 8414.2 | 7819.4 | 15961 |
| spacy-sentencizer | 573.9 | 302.3 | 1635 | 2245.7 | 1124.0 | 6900 |
| yasbd | 385.4 | 351.0 | 1582 | 1373.8 | 1538.9 | 5983 |

Note that higher counts in sentsplit/sentence-splitter/pysbd correlate with over-segmentation rather than proven gold boundaries.

## 4.5 Domain and Multilingual Stress Suites

Beyond the golden suites, we evaluate boundary fidelity and warm latency on ten targeted scenarios: normal English, complex academic prose (18 target sentences), newline continuation (7), emoji boundaries (6), informal chat logs (17), French compound abbreviations (4), Japanese `「...？」` quotes (24), Polish decimal/quote cases (18), Spanish guillemets/abbreviations (6), Greek multi-dot abbreviations (17), and Haitian Creole (24), noting that not every baseline supports every locale [4].

| Scenario | yasbd Sents / Warm (ms) | Runner-Up (Sents / Warm) | Primary Failure Mode Among Baselines |
| :--- | :---: | :--- | :--- |
| Complex academic | 18 / 5.16 | pysbd (21 / 11.20) | Splitting `Eq. (2)`, `Fig.`/`Sec.`, URL queries, or quotes |
| Newline continuation | 7 / 1.60 | nupunkt (7 / 0.07) | Splitting every `\n` (`pysbd`, `sentsplit`, `sentence-splitter`) |
| Emoji boundaries | 6 / 0.34 | pysbd (6 / 0.79) | Detaching emojis to next sentence or under-splitting |
| Chat log | 17 / 3.19 | nupunkt (40 / 0.38) | Over-splitting (`spacy`, `nupunkt`) or collapsing to 1 (`blingfire`) |
| French (`fr`) | 4 / 1.06 | blingfire (4 / 0.06) | Fragmenting `c.-à-d.`, `m.-à-j.`, `R.-V.`, `av.-j.-c.` |
| Japanese (`ja`) | 24 / 0.87 | sentencex (25 / 0.08) | Splitting inside `U+300C...U+FF1F` or ignoring `U+3002`/`U+FF1F` |
| Polish (`pl`) | 18 / 2.42 | blingfire (17 / 0.08) | Splitting `godz.`, `tj.`, `ul.`, `m.in.`, or quotes |
| Spanish (`es`) | 6 / 1.68 | nupunkt (7 / 0.11) | Splitting `Cía.`, `Asoc.`, `p. ej.`, or guillemets |
| Greek (`el`) | 17 / 2.11 | blingfire (20 / 0.10) | Splitting `π.μ.`, `κ.`, `χλμ.`, or detaching quotes |
| Haitian Creole (`ht`) | 24 / 1.80 | pysbd (24 / 4.13) | Splitting `St.`, `fig.`, `p.` or merging `2 p.m.` |
