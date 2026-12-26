# Benchmarks

_Last updated: 2026-12-26_

So you want to know how yasbd stacks up against the competition? Fair enough. Here are the contenders:

| Library | Version | About | Source |
|---|---|---|---|
| pysbd | 0.3.4 | Rule-based, 23 langs, EMNLP 2020 paper. The incumbent yasbd was built to fix. | [GitHub](https://github.com/nipunsadvilkar/pySBD) / [pypi](https://pypi.org/project/pysbd/) |
| sentencex | 1.0.42 | Rust core + Python bindings, ~300 langs. Opinionated: prefer no split over wrong split. | [GitHub](https://github.com/wikimedia/sentencex) / [pypi](https://pypi.org/project/sentencex/) |
| sentsplit | 1.0.8 | CRF model + regex hybrid, 12 langs. Trainable custom models. Heavier. | [GitHub](https://github.com/zaemyung/sentsplit) / [pypi](https://pypi.org/project/sentsplit/) |
| nupunkt | 0.8.0 | Zero deps, legal-text optimized. Claims 91.1% precision at 10M chars/sec. ~12 langs. | [GitHub](https://github.com/alea-institute/nupunkt) / [pypi](https://pypi.org/project/nupunkt/) |
| blingfire | 0.1.8 | Microsoft C++ FSM + Python bindings. Language agnostic. | [GitHub](https://github.com/microsoft/BlingFire) / [pypi](https://pypi.org/project/blingfire/) |
| sentence-splitter | 1.4 | Heuristic algorithm from Europarl (Koehn/Schroeder). Archived 2025. | [GitHub](https://github.com/mediacloud/sentence-splitter) / [pypi](https://pypi.org/project/sentence-splitter/) |
| spaCy-sentencizer | 3.8.21 | Rule-based pipeline component, 75+ langs. No dependency parser needed. | [GitHub](https://github.com/explosion/spaCy/blob/master/spacy/pipeline/sentencizer.pyx) / [pypi](https://pypi.org/project/spacy/) |
| yasbd | 1.1.1 | Pure Python, 39 langs. Pointer-based SBD with pysbd adapter. | *(this repo)* |

Versions are the ones these numbers were measured against and are pinned in the `bench` extra of `pyproject.toml`.

Not every library supports every language. We picked multiple languages that stress different weaknesses.

The format is simple: throw edge cases at each library. Does it split where it should not? Does it preserve abbreviations, quotes, URLs, and mixed-language text? Pass or fail, no stopwatch needed. Warm timings are recorded for reference but accuracy is the point.

> [!NOTE]
> All benchmarks run on an Acer Chromebook (Crostini) with Intel Celeron N4020 @ 1.10GHz, 2.7GB RAM,
> except the book benchmarks which were run on Google Compute Engine (Python 3, 12.7 GB RAM).
> Results will be faster on modern hardware.

## EN Golden benchmark

Aggregate score across all 112 English edge cases in [`EN_GOLDEN_DATA.py`](https://github.com/speedyk-005/yasbd-lib/blob/main/benchmarks/EN_GOLDEN_DATA.py) via [`run_golden.py`](https://github.com/speedyk-005/yasbd-lib/blob/main/benchmarks/run_golden.py). Expanded from pysbd's original 48 to 112 cases: we removed biased/wrong expectations (like splitting mid-ellipsis or bad punctuation in dialog) and added cases for abbreviation chains, contiguous terminators, exclamation-safe words, academic citations, and more.

The **Exact Match** column is a strict sentence-string equality check shown as passed/total (percentage). Alongside it, we report boundary-level **Precision**, **Recall**, and **F1** computed by [`scorer.py`](https://github.com/speedyk-005/yasbd-lib/blob/main/benchmarks/scorer.py).

### Boundary metric methodology

`evaluate_segmentation` scores against the *positions* where sentences end, not the sentence strings themselves, so a boundary that is merely shifted (e.g. trailing whitespace) still counts toward accuracy. Implementation:

1. **Word-level binary arrays.** Every sentence is split into words. The final word of each sentence is marked `1` (a sentence boundary); all other words are marked `0`.
2. **Alignment.** If the model dropped or added words, the two arrays differ in length. The shorter array is right-justified with `0` padding so both arrays share the final word's boundary marker.
3. **Confusion counts.** Each aligned word position is a True Positive (`1`/`1`), False Positive (`0`/`1`), or False Negative (`1`/`0`).
4. **Averages.** TP/FP/FN are summed across all 112 cases, then Precision = TP ÷ (TP+FP), Recall = TP ÷ (TP+FN), and F1 = the harmonic mean of the two.

All three are bounded `[0, 1]`; they fall back to `0.0` when no useful boundary signal exists (e.g. an empty gold).

| Library | Exact Match | Precision | Recall | F1 |
|---|---|---|---|---|
| **yasbd** | 111/112 (99.1%) | **100.0%** | **99.5%** | **99.7%** |
| pysbd | 89/112 (79.5%) | 89.7% | 92.6% | 91.1% |
| blingfire | 88/112 (78.6%) | 86.6% | 89.4% | 88.0% |
| sentencex | 87/112 (77.7%) | 87.6% | 90.4% | 89.0% |
| nupunkt | 83/112 (74.1%) | 88.6% | 87.2% | 87.9% |
| sentsplit | 72/112 (64.3%) | 89.6% | 82.4% | 85.9% |
| sentence-splitter | 69/112 (61.6%) | 79.7% | 85.6% | 82.6% |
| spacy-sentencizer | 58/112 (51.8%) | 75.4% | 84.6% | 79.7% |

yasbd achieves 111/112 (99.1%) with zero false positives. The only failing case is the lowercased-starter example beginning `Have you heard of the new library.`

## GENIA benchmark

Evaluated on 2,000 biomedical abstracts from the GENIA corpus 3.02 (16,484 gold sentences) via [`run_golden.py`](https://github.com/speedyk-005/yasbd-lib/blob/main/benchmarks/run_golden.py). If `benchmarks/genia_abstract.xml` is missing, the script auto-extracts it from `GENIAcorpus3.02.tgz` in the project root or `benchmarks/`; otherwise it skips with setup instructions.

| Library | Exact Match | Precision | Recall | F1 |
|---|---|---|---|---|
| sentencex | **1847/2000 (92.3%)** | 99.2% | 98.9% | 99.0% |
| **yasbd** | 1834/2000 (91.7%) | **99.7%** | **99.0%** | **99.4%** |
| blingfire | 1820/2000 (91.0%) | 99.7% | 98.9% | 99.3% |
| pysbd | 1790/2000 (89.5%) | 98.7% | 98.8% | 98.8% |
| sentence-splitter | 1770/2000 (88.5%) | 99.6% | 98.6% | 99.1% |
| nupunkt | 1744/2000 (87.2%) | 99.6% | 98.4% | 99.0% |
| spacy-sentencizer | 1607/2000 (80.3%) | 97.6% | 96.0% | 96.8% |
| sentsplit | 1413/2000 (70.7%) | 96.2% | 97.2% | 96.7% |

sentencex posts the highest exact-match rate (92.3%), while yasbd leads boundary-level F1 at 99.4% with 99.7% precision.

## Book benchmarks

Real-world performance on full-length books via [`bench_books.py`](https://github.com/speedyk-005/yasbd-lib/blob/main/benchmarks/bench_books.py).

### Alice in Wonderland (144,696 chars)

| Library | Cold (ms) | Warm (ms) | Sentences |
|---|---|---|---|
| blingfire | 14.0 | 9.6 | 1122 |
| nupunkt | 44.1 | 8.4 | 1368 |
| pysbd | 1370.6 | 1381.0 | 3362 |
| sentence-splitter | 453.4 | 408.0 | 3930 |
| sentencex | 4.7 | 2.7 | 2047 |
| sentsplit | 1441.2 | 1640.7 | 4000 |
| spacy-sentencizer | 573.9 | 302.3 | 1635 |
| yasbd | 385.4 | 351.0 | 1582 |

### Adventures of Sherlock Holmes (593,911 chars)

| Library | Cold (ms) | Warm (ms) | Sentences |
|---|---|---|---|
| blingfire | 44.1 | 44.2 | 5185 |
| nupunkt | 166.6 | 44.6 | 6605 |
| pysbd | 15024.1 | 15155.3 | 14501 |
| sentence-splitter | 8819.9 | 9184.0 | 16269 |
| sentencex | 17.9 | 23.9 | 7203 |
| sentsplit | 8414.2 | 7819.4 | 15961 |
| spacy-sentencizer | 2245.7 | 1124.0 | 6900 |
| yasbd | 1373.8 | 1538.9 | 5983 |

> **Runtime:** ~4 min 30 sec on a single machine (8 segmenters × 2 books).

<p align="center">
  <img src="bench.png" alt="SBD Benchmark Performance" width="800"/>
</p>

## Accuracy results

### Normal text

The baseline. Standard English with titles, URLs, and decimal numbers. Every library should ace this.

```txt
Dr. Anthony Fauci served as the director of the National Institute of Allergy and Infectious Diseases for 38 years. He retired in December 2022. "I want to let the next generation take over," he said in an interview. His work, which began under President Reagan, spanned six presidential administrations. According to a 2021 report in The Lancet, the U.S. invested over $100 billion in pandemic preparedness. "That money saved lives," Fauci noted. See nih.gov for more details.
```

<details>
<summary>click to see output</summary>

```txt
  yasbd [en]:
    1: 'Dr. Anthony Fauci served as the director of the National Institute of Allergy and Infectious Diseases for 38 years.'
    2: 'He retired in December 2022.'
    3: '"I want to let the next generation take over," he said in an interview.'
    4: 'His work, which began under President Reagan, spanned six presidential administrations.'
    5: 'According to a 2021 report in The Lancet, the U.S. invested over $100 billion in pandemic preparedness.'
    6: '"That money saved lives," Fauci noted.'
    7: 'See nih.gov for more details.'

  pysbd [en]:
    1: 'Dr. Anthony Fauci served as the director of the National Institute of Allergy and Infectious Diseases for 38 years. '
    2: 'He retired in December 2022. '
    3: '"I want to let the next generation take over," he said in an interview. '
    4: 'His work, which began under President Reagan, spanned six presidential administrations. '
    5: 'According to a 2021 report in The Lancet, the U.S. invested over $100 billion in pandemic preparedness. '
    6: '"That money saved lives," Fauci noted. '
    7: 'See nih.gov for more details.'

  sentencex [en]:
    1: 'Dr. Anthony Fauci served as the director of the National Institute of Allergy and Infectious Diseases for 38 years. '
    2: 'He retired in December 2022. '
    3: '"I want to let the next generation take over," he said in an interview. '
    4: 'His work, which began under President Reagan, spanned six presidential administrations. '
    5: 'According to a 2021 report in The Lancet, the U.S. invested over $100 billion in pandemic preparedness. '
    6: '"That money saved lives," Fauci noted. '
    7: 'See nih.gov for more details.'

  sentsplit [en]:
    1: 'Dr. Anthony Fauci served as the director of the National Institute of Allergy and Infectious Diseases for 38 years.'
    2: ' He retired in December 2022.'
    3: ' "I want to let the next generation take over," he said in an interview.'
    4: ' His work, which began under President Reagan, spanned six presidential administrations.'
    5: ' According to a 2021 report in The Lancet, the U.S. invested over $100 billion in pandemic preparedness.'
    6: ' "That money saved lives," Fauci noted.'
    7: ' See nih.gov for more details.'

  nupunkt [en]:
    1: 'Dr. Anthony Fauci served as the director of the National Institute of Allergy and Infectious Diseases for 38 years.'
    2: 'He retired in December 2022.'
    3: '"I want to let the next generation take over," he said in an interview.'
    4: 'His work, which began under President Reagan, spanned six presidential administrations.'
    5: 'According to a 2021 report in The Lancet, the U.S. invested over $100 billion in pandemic preparedness.'
    6: '"That money saved lives," Fauci noted.'
    7: 'See nih.gov for more details.'

  blingfire [en]:
    1: 'Dr. Anthony Fauci served as the director of the National Institute of Allergy and Infectious Diseases for 38 years.'
    2: 'He retired in December 2022.'
    3: '"I want to let the next generation take over," he said in an interview.'
    4: 'His work, which began under President Reagan, spanned six presidential administrations.'
    5: 'According to a 2021 report in The Lancet, the U.S. invested over $100 billion in pandemic preparedness.'
    6: '"That money saved lives," Fauci noted.'
    7: 'See nih.gov for more details.'

  sentence-splitter [en]:
    1: 'Dr. Anthony Fauci served as the director of the National Institute of Allergy and Infectious Diseases for 38 years.'
    2: 'He retired in December 2022.'
    3: '"I want to let the next generation take over," he said in an interview.'
    4: 'His work, which began under President Reagan, spanned six presidential administrations.'
    5: 'According to a 2021 report in The Lancet, the U.S. invested over $100 billion in pandemic preparedness.'
    6: '"That money saved lives," Fauci noted.'
    7: 'See nih.gov for more details.'
```
</details>

All libraries returned 7/7 sentences. `Dr.`, `U.S.`, `$100 billion`, `nih.gov` handled correctly across the board.

### Complex academic text

URLs with query parameters, inline citations, nested quotes, copyright notices. The kind of text that breaks naive splitters.

```txt
Dear Professor Johnson, I am writing to formally request an extension on the upcoming dissertation deadline.
Pursuant to Section 4.3(a)(ii) of the university handbook (see https://policies.example.edu/handbook.pdf), students are entitled to a 48-hour grace period under extenuating circumstances.
My advisor, Dr. Patel A. (M.D., Ph.D.), can corroborate my claim if needed.

The overall architecture is illustrated in Fig. 3. The proposed method consists of three stages: preprocessing, representation learning, and classification. Sec. 4.1 describes the preprocessing procedure in detail. In particular, the input is normalized according to Eq. (2), where x represents the original value and μ and σ denote the mean and standard deviation, respectively.

You can reach me at j.doe42@university.example.edu or visit my profile page at https://www.example.com/about?ref=dept&v=2.0#contact.

As Smith et al. (2021, pp. 128–129) noted: "The implications of this discovery are far-reaching (see also Jones & Lee, 2019; cf. Brown, 2018)."
However, critics argue that "the methodology employed was fundamentally flawed" — a claim the authors vehemently deny (see Appendix A, Fig. 7).

The witness testified: "He said — and I quote — 'I will not comply.' Then he turned around and left. I couldn't believe it."

Decoder-only v.s. Encoder-only. As shown in Figs. S3, S16b and S2, all membranes passed. The voltage was 0.5 V. The current reached 2.5 A. This exceeded expectations.

> The contact information is listed as tel. 555-0199 and fax 555-0188.
> Copyright © 2024 Example Corp. All rights reserved.
```

<details>
<summary>click to see output</summary>

```txt
  yasbd [en]:
    1: 'Dear Professor Johnson, I am writing to formally request an extension on the upcoming dissertation deadline.'
    2: 'Pursuant to Section 4.3(a)(ii) of the university handbook (see https://policies.example.edu/handbook.pdf), students are entitled to a 48-hour grace period under extenuating circumstances.'
    3: 'My advisor, Dr. Patel A. (M.D., Ph.D.), can corroborate my claim if needed.'
    4: 'The overall architecture is illustrated in Fig. 3.'
    5: 'The proposed method consists of three stages: preprocessing, representation learning, and classification.'
    6: 'Sec. 4.1 describes the preprocessing procedure in detail.'
    7: 'In particular, the input is normalized according to Eq. (2), where x represents the original value and μ and σ denote the mean and standard deviation, respectively.'
    8: 'You can reach me at j.doe42@university.example.edu or visit my profile page at https://www.example.com/about?ref=dept&v=2.0#contact.'
    9: 'As Smith et al. (2021, pp. 128–129) noted: "The implications of this discovery are far-reaching (see also Jones & Lee, 2019; cf. Brown, 2018)."'
    10: 'However, critics argue that "the methodology employed was fundamentally flawed" — a claim the authors vehemently deny (see Appendix A, Fig. 7).'
    11: 'The witness testified: "He said — and I quote — \'I will not comply.\' Then he turned around and left. I couldn\'t believe it."'
    12: 'Decoder-only v.s. Encoder-only.'
    13: 'As shown in Figs. S3, S16b and S2, all membranes passed.'
    14: 'The voltage was 0.5 V.'
    15: 'The current reached 2.5 A.'
    16: 'This exceeded expectations.'
    17: '> The contact information is listed as tel. 555-0199 and fax 555-0188.'
    18: '> Copyright © 2024 Example Corp. All rights reserved.'

  pysbd [en]:
    1: 'Dear Professor Johnson, I am writing to formally request an extension on the upcoming dissertation deadline.\n'
    2: 'Pursuant to Section 4.3(a)(ii) of the university handbook (see https://policies.example.edu/handbook.pdf), students are entitled to a 48-hour grace period under extenuating circumstances.\n'
    3: 'My advisor, Dr. Patel A. (M.D., Ph.D.), can corroborate my claim if needed.\n\n'
    4: 'The overall architecture is illustrated in Fig. 3. '
    5: 'The proposed method consists of three stages: preprocessing, representation learning, and classification. '
    6: 'Sec. 4.1 describes the preprocessing procedure in detail. '
    7: 'In particular, the input is normalized according to Eq. '
    8: '(2), where x represents the original value and μ and σ denote the mean and standard deviation, respectively.\n\n'
    9: 'You can reach me at j.doe42@university.example.edu or visit my profile page at https://www.example.com/about?'
    10: 'ref=dept&v=2.0#contact.\n\n'
    11: 'As Smith et al. (2021, pp. 128–129) noted: "The implications of this discovery are far-reaching (see also Jones & Lee, 2019; cf. Brown, 2018)."\n'
    12: 'However, critics argue that "the methodology employed was fundamentally flawed" — a claim the authors vehemently deny (see Appendix A, Fig. 7).\n\n'
    13: 'The witness testified: "He said — and I quote — \'I will not comply.\' Then he turned around and left. I couldn\'t believe it."\n\n'
    14: 'Decoder-only v.s. Encoder-only. '
    15: 'As shown in Figs. '
    16: 'S3, S16b and S2, all membranes passed. '
    17: 'The voltage was 0.5 V. The current reached 2.5 A. This exceeded expectations.\n\n'
    18: '> The contact information is listed as tel. '
    19: '555-0199 and fax 555-0188.\n'
    20: '> Copyright © 2024 Example Corp. '
    21: 'All rights reserved.'

  sentencex [en]:
    1: 'Dear Professor Johnson, I am writing to formally request an extension on the upcoming dissertation deadline.\n'
    2: 'Pursuant to Section 4.3(a)(ii) of the university handbook (see https://policies.example.edu/handbook.pdf), students are entitled to a 48-hour grace period under extenuating circumstances.\n'
    3: 'My advisor, Dr. Patel A. (M.D., Ph.D.), can corroborate my claim if needed.'
    4: '\n\n'
    5: 'The overall architecture is illustrated in Fig. 3. '
    6: 'The proposed method consists of three stages: preprocessing, representation learning, and classification. '
    7: 'Sec. 4.1 describes the preprocessing procedure in detail. '
    8: 'In particular, the input is normalized according to Eq. '
    9: '(2), where x represents the original value and μ and σ denote the mean and standard deviation, respectively.'
    10: '\n\n'
    11: 'You can reach me at j.doe42@university.example.edu or visit my profile page at https://www.example.com/about?ref=dept&v=2.0#contact.'
    12: '\n\n'
    13: 'As Smith et al. (2021, pp. 128–129) noted: "The implications of this discovery are far-reaching (see also Jones & Lee, 2019; cf. Brown, 2018)."\n'
    14: 'However, critics argue that "the methodology employed was fundamentally flawed" — a claim the authors vehemently deny (see Appendix A, Fig. 7).'
    15: '\n\n'
    16: 'The witness testified: "He said — and I quote — \'I will not comply.\' Then he turned around and left. I couldn\'t believe it."'
    17: '\n\n'
    18: 'Decoder-only v.s. Encoder-only. '
    19: 'As shown in Figs. '
    20: 'S3, S16b and S2, all membranes passed. '
    21: 'The voltage was 0.5 V. '
    22: 'The current reached 2.5 A. '
    23: 'This exceeded expectations.'
    24: '\n\n'
    25: '> The contact information is listed as tel. '
    26: '555-0199 and fax 555-0188.\n'
    27: '> Copyright © 2024 Example Corp. '
    28: 'All rights reserved.'

  sentsplit [en]:
    1: 'Dear Professor Johnson, I am writing to formally request an extension on the upcoming dissertation deadline.\n'
    2: 'Pursuant to Section 4.3(a)(ii) of the university handbook (see https://policies.example.edu/handbook.pdf), students are entitled to a 48-hour grace period under extenuating circumstances.\n'
    3: 'My advisor, Dr. Patel A. (M.D., Ph.D.), can corroborate my claim if needed.\n'
    4: '\n'
    5: 'The overall architecture is illustrated in Fig.'
    6: ' 3. The proposed method consists of three stages: preprocessing, representation learning, and classification.'
    7: ' Sec. 4.1 describes the preprocessing procedure in detail.'
    8: ' In particular, the input is normalized according to Eq. (2), where x represents the original value and μ and σ denote the mean and standard deviation, respectively.\n'
    9: '\n'
    10: 'You can reach me at j.doe42@university.example.edu or visit my profile page at https://www.example.com/about?ref=dept&v=2.0#contact.\n'
    11: '\n'
    12: 'As Smith et al. (2021, pp. 128–129) noted: "The implications of this discovery are far-reaching (see also Jones & Lee, 2019;'
    13: ' cf. Brown, 2018)."\n'
    14: 'However, critics argue that "the methodology employed was fundamentally flawed" — a claim the authors vehemently deny (see Appendix A, Fig. 7).\n'
    15: '\n'
    16: 'The witness testified: "He said — and I quote — \'I will not comply.\''
    17: ' Then he turned around and left.'
    18: ' I couldn\'t believe it."\n'
    19: '\n'
    20: 'Decoder-only v.s. Encoder-only.'
    21: ' As shown in Figs.'
    22: ' S3, S16b and S2, all membranes passed.'
    23: ' The voltage was 0.5 V.'
    24: ' The current reached 2.5 A.'
    25: ' This exceeded expectations.\n'
    26: '\n'
    27: '> The contact information is listed as tel. 555-0199 and fax 555-0188.\n'
    28: '> Copyright © 2024 Example Corp.'
    29: ' All rights reserved.'

  nupunkt [en]:
    1: 'Dear Professor Johnson, I am writing to formally request an extension on the upcoming dissertation deadline.'
    2: 'Pursuant to Section 4.3(a)(ii) of the university handbook (see https://policies.example.edu/handbook.pdf), students are entitled to a 48-hour grace period under extenuating circumstances.'
    3: 'My advisor, Dr. Patel A. (M.D., Ph.D.), can corroborate my claim if needed.'
    4: 'The overall architecture is illustrated in Fig. 3.'
    5: 'The proposed method consists of three stages: preprocessing, representation learning, and classification.'
    6: 'Sec. 4.1 describes the preprocessing procedure in detail.'
    7: 'In particular, the input is normalized according to Eq. (2), where x represents the original value and μ and σ denote the mean and standard deviation, respectively.'
    8: 'You can reach me at j.doe42@university.example.edu or visit my profile page at https://www.example.com/about?ref=dept&v=2.0#contact.'
    9: 'As Smith et al. (2021, pp. 128–129) noted: "The implications of this discovery are far-reaching (see also Jones & Lee, 2019; cf. Brown, 2018)."'
    10: 'However, critics argue that "the methodology employed was fundamentally flawed" — a claim the authors vehemently deny (see Appendix A, Fig. 7).'
    11: 'The witness testified: "He said — and I quote — \'I will not comply.\''
    12: 'Then he turned around and left.'
    13: 'I couldn\'t believe it."'
    14: 'Decoder-only v.s. Encoder-only.'
    15: 'As shown in Figs. S3, S16b and S2, all membranes passed.'
    16: 'The voltage was 0.5 V. The current reached 2.5 A. This exceeded expectations.'
    17: '> The contact information is listed as tel. 555-0199 and fax 555-0188.'
    18: '> Copyright © 2024 Example Corp.'
    19: 'All rights reserved.'

  blingfire [en]:
    1: 'Dear Professor Johnson, I am writing to formally request an extension on the upcoming dissertation deadline.'
    2: 'Pursuant to Section 4.3(a)(ii) of the university handbook (see https://policies.example.edu/handbook.pdf), students are entitled to a 48-hour grace period under extenuating circumstances.'
    3: 'My advisor, Dr. Patel A. (M.D., Ph.D.), can corroborate my claim if needed.'
    4: 'The overall architecture is illustrated in Fig. 3.'
    5: 'The proposed method consists of three stages: preprocessing, representation learning, and classification.'
    6: 'Sec. 4.1 describes the preprocessing procedure in detail.'
    7: 'In particular, the input is normalized according to Eq. (2), where x represents the original value and μ and σ denote the mean and standard deviation, respectively.'
    8: 'You can reach me at j.doe42@university.example.edu or visit my profile page at https://www.example.com/about?ref=dept&v=2.0#contact.'
    9: 'As Smith et al. (2021, pp. 128–129) noted: "The implications of this discovery are far-reaching (see also Jones & Lee, 2019; cf. Brown, 2018)."'
    10: 'However, critics argue that "the methodology employed was fundamentally flawed" — a claim the authors vehemently deny (see Appendix A, Fig. 7).'
    11: 'The witness testified: "He said — and I quote — \'I will not comply.\''
    12: 'Then he turned around and left.'
    13: 'I couldn\'t believe it."'
    14: 'Decoder-only v.s. Encoder-only.'
    15: 'As shown in Figs. S3, S16b and S2, all membranes passed.'
    16: 'The voltage was 0.5 V.'
    17: 'The current reached 2.5 A.'
    18: 'This exceeded expectations.  > The contact information is listed as tel. 555-0199 and fax 555-0188. > Copyright © 2024 Example Corp.'
    19: 'All rights reserved.'

  sentence-splitter [en]:
    1: 'Dear Professor Johnson, I am writing to formally request an extension on the upcoming dissertation deadline.'
    2: 'Pursuant to Section 4.3(a)(ii) of the university handbook (see https://policies.example.edu/handbook.pdf), students are entitled to a 48-hour grace period under extenuating circumstances.'
    3: 'My advisor, Dr. Patel A. (M.D., Ph.D.), can corroborate my claim if needed.'
    4: ''
    5: 'The overall architecture is illustrated in Fig. 3.'
    6: 'The proposed method consists of three stages: preprocessing, representation learning, and classification.'
    7: 'Sec.'
    8: '4.1 describes the preprocessing procedure in detail.'
    9: 'In particular, the input is normalized according to Eq.'
    10: '(2), where x represents the original value and μ and σ denote the mean and standard deviation, respectively.'
    11: ''
    12: 'You can reach me at j.doe42@university.example.edu or visit my profile page at https://www.example.com/about?ref=dept&v=2.0#contact.'
    13: ''
    14: 'As Smith et al. (2021, pp. 128–129) noted: "The implications of this discovery are far-reaching (see also Jones & Lee, 2019; cf. Brown, 2018)."'
    15: 'However, critics argue that "the methodology employed was fundamentally flawed" — a claim the authors vehemently deny (see Appendix A, Fig. 7).'
    16: ''
    17: 'The witness testified: "He said — and I quote — \'I will not comply.\''
    18: 'Then he turned around and left.'
    19: 'I couldn\'t believe it."'
    20: ''
    21: 'Decoder-only v.s.'
    22: 'Encoder-only.'
    23: 'As shown in Figs.'
    24: 'S3, S16b and S2, all membranes passed.'
    25: 'The voltage was 0.5 V. The current reached 2.5 A. This exceeded expectations.'
    26: ''
    27: '> The contact information is listed as tel.'
    28: '555-0199 and fax 555-0188.'
    29: '> Copyright © 2024 Example Corp. All rights reserved.'

  spacy-sentencizer [en]:
    1: 'Dear Professor Johnson, I am writing to formally request an extension on the upcoming dissertation deadline.'
    2: '\nPursuant to Section 4.3(a)(ii) of the university handbook (see https://policies.example.edu/handbook.pdf), students are entitled to a 48-hour grace period under extenuating circumstances.'
    3: '\nMy advisor, Dr. Patel A. (M.D., Ph.D.), can corroborate my claim if needed.'
    4: '\n\nThe overall architecture is illustrated in Fig.'
    5: '3.'
    6: 'The proposed method consists of three stages: preprocessing, representation learning, and classification.'
    7: 'Sec.'
    8: '4.1 describes the preprocessing procedure in detail.'
    9: 'In particular, the input is normalized according to Eq. ('
    10: '2), where x represents the original value and μ and σ denote the mean and standard deviation, respectively.'
    11: '\n\nYou can reach me at j.doe42@university.example.edu or visit my profile page at https://www.example.com/about?ref=dept&v=2.0#contact.'
    12: '\n\nAs Smith et al. ('
    13: '2021, pp.'
    14: '128–129) noted: "The implications of this discovery are far-reaching (see also Jones & Lee, 2019; cf.'
    15: 'Brown, 2018)."'
    16: '\nHowever, critics argue that "the methodology employed was fundamentally flawed" — a claim the authors vehemently deny (see Appendix A, Fig.'
    17: '7).'
    18: '\n\nThe witness testified: "He said — and I quote — \'I will not comply.\''
    19: 'Then he turned around and left.'
    20: 'I couldn\'t believe it."'
    21: '\n\nDecoder-only v.s. Encoder-only.'
    22: 'As shown in Figs.'
    23: 'S3, S16b and S2, all membranes passed.'
    24: 'The voltage was 0.5 V. The current reached 2.5 A. This exceeded expectations.'
    25: '\n\n> The contact information is listed as tel.'
    26: '555-0199 and fax 555-0188.'
    27: '\n> Copyright © 2024 Example Corp. All rights reserved.'
```
</details>

| Rank | Library | N sents | Warm Time (ms) | The Verdict |
| --- | --- | --- | --- | --- |
| **1** | **yasbd** | **18** | 5.16 | **Best overall.** Keeps `Fig. 3`, `Sec. 4.1`, `Eq. (2)`, URL/query, citations, and quoted testimony intact. |
| **2** | **pysbd** | 21 | 11.20 | Keeps `Fig.`/`Sec.`/citations, but splits `Eq. (2)` and breaks the URL query and contact line. |
| **3** | **nupunkt** | 19 | 0.25 | Clean abbreviations/URL/citations; splits quoted testimony into 3 and also splits the copyright notice. |
| **4** | **blingfire** | 19 | 0.18 | **Very fast.** Splits quoted testimony into 3 and merges the two blockquote lines oddly, but keeps URLs intact. |
| **5** | **sentencex** | 28 | 0.06 | **Fastest, but noisy.** Emits blank paragraph fragments and splits `Eq.` and `tel.`. |
| **6** | **spacy-sentencizer** | 27 | 5.39 | **Splits abbreviations and citations:** `Fig.`, `Sec.`, `Eq.`, `Smith et al.`, `pp.`, `cf.`, `tel.`. |
| **7** | **sentence-splitter** | 29 | 5.04 | **Empty-line fragments; splits `Sec.`, `Eq.`, and `tel.`.** |
| **8** | **sentsplit** | 29 | 22.22 | **Slowest here.** Splits `Fig.`, `cf.`, quoted testimony, and newlines. |

### Newline continuation

Sentences that wrap across lines should not be split. This tests whether the library treats `\n` as a sentence boundary or just whitespace.

```txt
This is a sentence that wraps
to a second line but should not be split into two.
Smith went to Washington
and met with the president. The URL https://example.com/path/to/page
has a long path. She said "I am not going
to let this happen" and walked out.
The results (see figure 3 for details)
showed a significant improvement.
Pursuant to Section 4.3(a)(ii) of the handbook,
students are entitled to a 48-hour grace period.
The conference on the history of America,
including the events of the nineteenth century, was retransmitted.
```

<details>
<summary>click to see output</summary>

```txt
  yasbd [en]:
    1: 'This is a sentence that wraps\nto a second line but should not be split into two.'
    2: 'Smith went to Washington\nand met with the president.'
    3: 'The URL https://example.com/path/to/page\nhas a long path.'
    4: 'She said "I am not going\nto let this happen" and walked out.'
    5: 'The results (see figure 3 for details)\nshowed a significant improvement.'
    6: 'Pursuant to Section 4.3(a)(ii) of the handbook,\nstudents are entitled to a 48-hour grace period.'
    7: 'The conference on the history of America,\nincluding the events of the nineteenth century, was retransmitted.'

  pysbd [en]:
    1: 'This is a sentence that wraps\n'
    2: 'to a second line but should not be split into two.\n'
    3: 'Smith went to Washington\n'
    4: 'and met with the president. '
    5: 'The URL https://example.com/path/to/page\n'
    6: 'has a long path. '
    7: 'She said "I am not going\n'
    8: 'to let this happen" and walked out.\n'
    9: 'The results (see figure 3 for details)\n'
    10: 'showed a significant improvement.\n'
    11: 'Pursuant to Section 4.3(a)(ii) of the handbook,\n'
    12: 'students are entitled to a 48-hour grace period.\n'
    13: 'The conference on the history of America,\n'
    14: 'including the events of the nineteenth century, was retransmitted.'

  sentencex [en]:
    1: 'This is a sentence that wraps\nto a second line but should not be split into two.\n'
    2: 'Smith went to Washington\nand met with the president. '
    3: 'The URL https://example.com/path/to/page\nhas a long path. '
    4: 'She said "I am not going\nto let this happen" and walked out.\n'
    5: 'The results (see figure 3 for details)\nshowed a significant improvement.\n'
    6: 'Pursuant to Section 4.3(a)(ii) of the handbook,\nstudents are entitled to a 48-hour grace period.\n'
    7: 'The conference on the history of America,\nincluding the events of the nineteenth century, was retransmitted.'

  sentsplit [en]:
    1: 'This is a sentence that wraps\n'
    2: 'to a second line but should not be split into two.\n'
    3: 'Smith went to Washington\n'
    4: 'and met with the president.'
    5: ' The URL https://example.com/path/to/page\n'
    6: 'has a long path.'
    7: ' She said "I am not going\n'
    8: 'to let this happen" and walked out.\n'
    9: 'The results (see figure 3 for details)\n'
    10: 'showed a significant improvement.\n'
    11: 'Pursuant to Section 4.3(a)(ii) of the handbook,\n'
    12: 'students are entitled to a 48-hour grace period.\n'
    13: 'The conference on the history of America,\n'
    14: 'including the events of the nineteenth century, was retransmitted.'

  nupunkt [en]:
    1: 'This is a sentence that wraps\nto a second line but should not be split into two.'
    2: 'Smith went to Washington\nand met with the president.'
    3: 'The URL https://example.com/path/to/page\nhas a long path.'
    4: 'She said "I am not going\nto let this happen" and walked out.'
    5: 'The results (see figure 3 for details)\nshowed a significant improvement.'
    6: 'Pursuant to Section 4.3(a)(ii) of the handbook,\nstudents are entitled to a 48-hour grace period.'
    7: 'The conference on the history of America,\nincluding the events of the nineteenth century, was retransmitted.'

  blingfire [en]:
    1: 'This is a sentence that wraps to a second line but should not be split into two.'
    2: 'Smith went to Washington and met with the president.'
    3: 'The URL https://example.com/path/to/page has a long path.'
    4: 'She said "I am not going to let this happen" and walked out.'
    5: 'The results (see figure 3 for details) showed a significant improvement.'
    6: 'Pursuant to Section 4.3(a)(ii) of the handbook, students are entitled to a 48-hour grace period.'
    7: 'The conference on the history of America, including the events of the nineteenth century, was retransmitted.'

  sentence-splitter [en]:
    1: 'This is a sentence that wraps'
    2: 'to a second line but should not be split into two.'
    3: 'Smith went to Washington'
    4: 'and met with the president.'
    5: 'The URL https://example.com/path/to/page'
    6: 'has a long path.'
    7: 'She said "I am not going'
    8: 'to let this happen" and walked out.'
    9: 'The results (see figure 3 for details)'
    10: 'showed a significant improvement.'
    11: 'Pursuant to Section 4.3(a)(ii) of the handbook,'
    12: 'students are entitled to a 48-hour grace period.'
    13: 'The conference on the history of America,'
    14: 'including the events of the nineteenth century, was retransmitted.'

  spacy-sentencizer [en]:
    1: 'This is a sentence that wraps\nto a second line but should not be split into two.'
    2: '\nSmith went to Washington\nand met with the president.'
    3: 'The URL https://example.com/path/to/page\nhas a long path.'
    4: 'She said "I am not going\nto let this happen" and walked out.'
    5: '\nThe results (see figure 3 for details)\nshowed a significant improvement.'
    6: '\nPursuant to Section 4.3(a)(ii) of the handbook,\nstudents are entitled to a 48-hour grace period.'
    7: '\nThe conference on the history of America,\nincluding the events of the nineteenth century, was retransmitted.'
```
</details>

| Rank | Library | Sents | Warm Time (ms) | The Verdict |
| --- | --- | --- | --- | --- |
| **1** | **yasbd** | **7** | 1.60 | **Cleanest preservation.** Joins all wrapped lines while keeping exact sentence boundaries. |
| **2** | **nupunkt** | **7** | 0.07 | **Matches `yasbd` boundaries** at ~23× lower warm latency. |
| **3** | **sentencex** | 7 | 0.01 | **Fastest; right boundaries, but leaves trailing `\n` and spaces on wrapped lines.** |
| **4** | **blingfire** | 7 | 0.07 | **Clean sentences; normalizes newlines to spaces.** |
| **5** | **spacy-sentencizer** | 7 | 2.70 | **Right sentence count, but leaves leading `\n` attached to later sentences.** |
| **6** | **pysbd** | **14** | 3.84 | **Splits on every `\n`.** Line wrapping breaks segmentation. |
| **7** | **sentsplit** | **14** | 12.17 | **Splits on every `\n` and adds leading spaces; slowest here.** |
| **8** | **sentence-splitter** | **14** | 1.40 | **Splits on every `\n` into separate line fragments.** |

### Emoji boundaries

Emoji are increasingly common in modern text. The question: does the emoji belong to the preceding sentence (it's a reaction) or the next one (it sets the tone)? The answer is ambiguous by nature, but a good SBD should keep them attached to the preceding sentence rather than fragmenting them off.

```txt
Hello world. 😊 How are you? Nice work! 👍 Next step. Done. 🎉 Amazing result.
```

<details>
<summary>click to see output</summary>

```txt
  yasbd [en]:
    1: 'Hello world. 😊'
    2: 'How are you?'
    3: 'Nice work! 👍'
    4: 'Next step.'
    5: 'Done. 🎉'
    6: 'Amazing result.'

  pysbd [en]:
    1: 'Hello world. '
    2: '😊 How are you? '
    3: 'Nice work! '
    4: '👍 Next step. '
    5: 'Done. '
    6: '🎉 Amazing result.'

  sentencex [en]:
    1: 'Hello world. '
    2: '😊 How are you? '
    3: 'Nice work! '
    4: '👍 Next step. '
    5: 'Done. '
    6: '🎉 Amazing result.'

  sentsplit [en]:
    1: 'Hello world.'
    2: ' 😊 How are you?'
    3: ' Nice work!'
    4: ' 👍 Next step.'
    5: ' Done. 🎉 Amazing result.'

  nupunkt [en]:
    1: 'Hello world.'
    2: '😊 How are you?'
    3: 'Nice work!'
    4: '👍 Next step.'
    5: 'Done.'
    6: '🎉 Amazing result.'

  blingfire [en]:
    1: 'Hello world. 😊 How are you?'
    2: 'Nice work! 👍 Next step. Done. 🎉 Amazing result.'

  sentence-splitter [en]:
    1: 'Hello world. 😊 How are you?'
    2: 'Nice work! 👍 Next step.'
    3: 'Done. 🎉 Amazing result.'

  spacy-sentencizer [en]:
    1: 'Hello world.'
    2: '😊 How are you?'
    3: 'Nice work!'
    4: '👍 Next step.'
    5: 'Done.'
    6: '🎉 Amazing result.'
```
</details>

| Rank | Library | N sents | Warm Time (ms) | The Verdict |
| --- | --- | --- | --- | --- |
| **1** | **yasbd** | 6 | 0.34 | **Emoji stays attached.** Keeps punctuation + emoji with the preceding sentence and outputs clean boundaries. |
| **2** | **pysbd** | 6 | 0.79 | **Detaches each emoji.** Same count, but places emojis at the start of the following sentence. |
| **3** | **sentencex** | 6 | 0.01 | **Fastest, but detaches emojis** into the following sentence just like `pysbd`. |
| **4** | **nupunkt** | 6 | 0.06 | **Also detaches emojis** onto the start of the next sentence. |
| **5** | **spacy-sentencizer** | 6 | 0.13 | **Detaches emojis** onto the start of the next sentence. |
| **6** | **sentsplit** | 5 | 1.51 | **Under-splits and adds leading spaces.** Merges `Done. 🎉 Amazing result.` into one sentence. |
| **7** | **sentence-splitter** | 3 | 0.50 | **Heavily under-splits.** Collapses text into 3 chunks, though emojis stay with their preceding text. |
| **8** | **blingfire** | 2 | 0.02 | **Under-splits badly.** Merges the first half and second half into just 2 sentences. |

---

### Chat Log

This conversational chat context completely turns the rankings upside down. Standard rule-based or academic models fall apart here due to informal punctuation (multiple punctuation marks like `!!!`, `???`), lowercase abbreviations (`a.m.`, `dr.`, `sec.`), and lack of proper capitalization.

```txt
Hey!!! how r u doing??? i'm good... just finished work cool!!! wanna grab dinner later?? sure!!! where should we meet??? maybe 7pm???
lol. OK.... sure?? fine. nah. idk. maybe. bruh. what even is this. broh !! 
that is so sad 😭 I tougja we were friends.
nah idk man. maybe it works... maybe not lol. i checked the logs at 3.14 a.m. and everything looked fine?? then the server just died.
bruh. no warning no crash dump nothing. wait... did you even restart it or just stare at the terminal again.
ngl the cpu hit 99.9% for like 20 mins straigja. btw i found the backup at jatps://test.example.org/logs/v2.1/index.jaml.
dont touch it pls. also dr. kim said the patch from frn. 12 wasnt stable. kinda obvious now tbh. the db kept throwing ref. errors after sec. 4 loaded.
weird thing is user no. 7 was still connected at 2 a.m. somehow. lmao this whole system feels haunted. ok so i reran the job... still broken. nice.
absolutely elite engineering rigja there. maybe rollback?? maybe pray?? idk anymore 😭
Have you heard of the new library. it's maverlous! i love it. you'll love it too.
```

<details>
<summary>click to see output</summary>

```txt
  yasbd [en]:
    1: "Hey!!! how r u doing??? i'm good... just finished work cool!!! wanna grab dinner later?? sure!!! where should we meet??? maybe 7pm???"
    2: 'lol.'
    3: 'OK.... sure?? fine. nah. idk. maybe. bruh.'
    4: 'what even is this. broh !!'
    5: 'that is so sad 😭 I tougja we were friends.'
    6: 'nah idk man. maybe it works... maybe not lol.'
    7: 'i checked the logs at 3.14 a.m. and everything looked fine?? then the server just died.'
    8: 'bruh. no warning no crash dump nothing. wait... did you even restart it or just stare at the terminal again.'
    9: 'ngl the cpu hit 99.9% for like 20 mins straigja. btw i found the backup at jatps://test.example.org/logs/v2.1/index.jaml.'
    10: 'dont touch it pls. also dr. kim said the patch from frn.'
    11: '12 wasnt stable. kinda obvious now tbh.'
    12: 'the db kept throwing ref. errors after sec. 4 loaded.'
    13: 'weird thing is user no. 7 was still connected at 2 a.m. somehow. lmao this whole system feels haunted. ok so i reran the job... still broken. nice.'
    14: 'absolutely elite engineering rigja there. maybe rollback?? maybe pray?? idk anymore 😭'
    15: 'Have you heard of the new library.'
    16: "it's maverlous!"
    17: "i love it. you'll love it too."

  pysbd [en]:
    1: "Hey!!! how r u doing??? i'm good... just finished work cool!!! wanna grab dinner later?? "
    2: 'sure!!! where should we meet??? maybe 7pm???\n'
    3: 'lol. '
    4: 'OK.... sure?? '
    5: 'fine. '
    6: 'nah. '
    7: 'idk. '
    8: 'maybe. '
    9: 'bruh. '
    10: 'what even is this. '
    11: 'broh !! \n'
    12: 'that is so sad 😭 I tougja we were friends.\n'
    13: 'nah idk man. maybe it works... maybe not lol. '
    14: 'i checked the logs at 3.14 a.m. and everything looked fine?? '
    15: 'then the server just died.\n'
    16: 'bruh. '
    17: 'no warning no crash dump nothing. '
    18: 'wait... did you even restart it or just stare at the terminal again.\n'
    19: 'ngl the cpu hit 99.9% for like 20 mins straigja. '
    20: 'btw i found the backup at jatps://test.example.org/logs/v2.1/index.jaml.\n'
    21: 'dont touch it pls. '
    22: 'also dr. kim said the patch from frn. '
    23: '12 wasnt stable. '
    24: 'kinda obvious now tbh. '
    25: 'the db kept throwing ref. errors after sec. 4 loaded.\n'
    26: 'weird thing is user no. 7 was still connected at 2 a.m. somehow. '
    27: 'lmao this whole system feels haunted. '
    28: 'ok so i reran the job... still broken. '
    29: 'nice.\n'
    30: 'absolutely elite engineering rigja there. '
    31: 'maybe rollback?? '
    32: 'maybe pray?? '
    33: 'idk anymore 😭\n'
    34: 'Have you heard of the new library. '
    35: "it's maverlous! i love it. "
    36: "you'll love it too."

  sentencex [en]:
    1: "Hey!!! how r u doing??? i'm good... just finished work cool!!! wanna grab dinner later?? sure!!! where should we meet??? maybe 7pm???\nlol. "
    2: 'OK.... sure?? fine. '
    3: 'nah. '
    4: 'idk. '
    5: 'maybe. '
    6: 'bruh. '
    7: 'what even is this. '
    8: 'broh !! \nthat is so sad 😭 I tougja we were friends.\n'
    9: 'nah idk man. '
    10: 'maybe it works... maybe not lol. '
    11: 'i checked the logs at 3.14 a.m. and everything looked fine?? then the server just died.\n'
    12: 'bruh. '
    13: 'no warning no crash dump nothing. '
    14: 'wait... did you even restart it or just stare at the terminal again.\n'
    15: 'ngl the cpu hit 99.9% for like 20 mins straigja. '
    16: 'btw i found the backup at jatps://test.example.org/logs/v2.1/index.jaml.\n'
    17: 'dont touch it pls. '
    18: 'also dr. kim said the patch from frn. '
    19: '12 wasnt stable. '
    20: 'kinda obvious now tbh. '
    21: 'the db kept throwing ref. errors after sec. 4 loaded.\n'
    22: 'weird thing is user no. 7 was still connected at 2 a.m. somehow. '
    23: 'lmao this whole system feels haunted. '
    24: 'ok so i reran the job... still broken. '
    25: 'nice.\n'
    26: 'absolutely elite engineering rigja there. '
    27: 'maybe rollback?? maybe pray?? idk anymore 😭\nHave you heard of the new library. '
    28: "it's maverlous! "
    29: 'i love it. '
    30: "you'll love it too."

  sentsplit [en]:
    1: 'Hey!!! how r u doing??'
    2: "? i'm good... just finished work cool!!!"
    3: ' wanna grab dinner later??'
    4: ' sure!!!'
    5: ' where should we meet??'
    6: '? maybe 7pm???\n'
    7: 'lol. OK.... sure??'
    8: ' fine. nah. idk. maybe. bruh. what even is this. broh !! \n'
    9: 'that is so sad 😭 I tougja we were friends.\n'
    10: 'nah idk man. maybe it works... maybe not lol. i checked the logs at 3.14 a.m. and everything looked fine??'
    11: ' then the server just died.\n'
    12: 'bruh. no warning no crash dump nothing. wait... did you even restart it or just stare at the terminal again.\n'
    13: 'ngl the cpu hit 99.9% for like 20 mins straigja. btw i found the backup at jatps://test.example.org/logs/v2.1/index.jaml.\n'
    14: 'dont touch it pls. also dr. kim said the patch from frn. 12 wasnt stable. kinda obvious now tbh. the db kept throwing ref. errors after sec. 4 loaded.\n'
    15: 'weird thing is user no. 7 was still connected at 2 a.m. somehow. lmao this whole system feels haunted. ok so i reran the job... still broken. nice.\n'
    16: 'absolutely elite engineering rigja there. maybe rollback??'
    17: ' maybe pray??'
    18: ' idk anymore 😭\n'
    19: "Have you heard of the new library. it's maverlous!"
    20: " i love it. you'll love it too."

  nupunkt [en]:
    1: 'Hey!!!'
    2: 'how r u doing???'
    3: "i'm good... just finished work cool!!!"
    4: 'wanna grab dinner later??'
    5: 'sure!!!'
    6: 'where should we meet???'
    7: 'maybe 7pm???'
    8: 'lol.'
    9: 'OK.... sure??'
    10: 'fine.'
    11: 'nah.'
    12: 'idk.'
    13: 'maybe.'
    14: 'bruh.'
    15: 'what even is this.'
    16: 'broh !!'
    17: 'that is so sad 😭 I tougja we were friends.'
    18: 'nah idk man.'
    19: 'maybe it works... maybe not lol.'
    20: 'i checked the logs at 3.14 a.m. and everything looked fine??'
    21: 'then the server just died.'
    22: 'bruh.'
    23: 'no warning no crash dump nothing.'
    24: 'wait... did you even restart it or just stare at the terminal again.'
    25: 'ngl the cpu hit 99.9% for like 20 mins straigja.'
    26: 'btw i found the backup at jatps://test.example.org/logs/v2.1/index.jaml.'
    27: 'dont touch it pls. also dr. kim said the patch from frn. 12 wasnt stable.'
    28: 'kinda obvious now tbh.'
    29: 'the db kept throwing ref. errors after sec. 4 loaded.'
    30: 'weird thing is user no. 7 was still connected at 2 a.m. somehow.'
    31: 'lmao this whole system feels haunted.'
    32: 'ok so i reran the job... still broken.'
    33: 'nice.'
    34: 'absolutely elite engineering rigja there.'
    35: 'maybe rollback??'
    36: 'maybe pray??'
    37: 'idk anymore 😭\nHave you heard of the new library.'
    38: "it's maverlous!"
    39: 'i love it.'
    40: "you'll love it too."

  blingfire [en]:
    1: "Hey!!! how r u doing??? i'm good... just finished work cool!!! wanna grab dinner later?? sure!!! where should we meet??? maybe 7pm??? lol. OK.... sure?? fine. nah. idk. maybe. bruh. what even is this. broh !!  that is so sad 😭 I tougja we were friends. nah idk man. maybe it works... maybe not lol. i checked the logs at 3.14 a.m. and everything looked fine?? then the server just died. bruh. no warning no crash dump nothing. wait... did you even restart it or just stare at the terminal again. ngl the cpu hit 99.9% for like 20 mins straigja. btw i found the backup at jatps://test.example.org/logs/v2.1/index.jaml. dont touch it pls. also dr. kim said the patch from frn. 12 wasnt stable. kinda obvious now tbh. the db kept throwing ref. errors after sec. 4 loaded. weird thing is user no. 7 was still connected at 2 a.m. somehow. lmao this whole system feels haunted. ok so i reran the job... still broken. nice. absolutely elite engineering rigja there. maybe rollback?? maybe pray?? idk anymore 😭 Have you heard of the new library. it's maverlous! i love it. you'll love it too."

  sentence-splitter [en]:
    1: "Hey!!! how r u doing??? i'm good... just finished work cool!!! wanna grab dinner later?? sure!!! where should we meet??? maybe 7pm???"
    2: 'lol.'
    3: 'OK.... sure?? fine. nah. idk. maybe. bruh. what even is this. broh !!'
    4: 'that is so sad 😭 I tougja we were friends.'
    5: 'nah idk man. maybe it works... maybe not lol. i checked the logs at 3.14 a.m. and everything looked fine?? then the server just died.'
    6: 'bruh. no warning no crash dump nothing. wait... did you even restart it or just stare at the terminal again.'
    7: 'ngl the cpu hit 99.9% for like 20 mins straigja. btw i found the backup at jatps://test.example.org/logs/v2.1/index.jaml.'
    8: 'dont touch it pls. also dr. kim said the patch from frn.'
    9: '12 wasnt stable. kinda obvious now tbh. the db kept throwing ref. errors after sec.'
    10: '4 loaded.'
    11: 'weird thing is user no. 7 was still connected at 2 a.m. somehow. lmao this whole system feels haunted. ok so i reran the job... still broken. nice.'
    12: 'absolutely elite engineering rigja there. maybe rollback?? maybe pray?? idk anymore 😭'
    13: "Have you heard of the new library. it's maverlous! i love it. you'll love it too."

  spacy-sentencizer [en]:
    1: 'Hey!!!'
    2: 'how r u doing???'
    3: "i'm good... just finished work cool!!!"
    4: 'wanna grab dinner later??'
    5: 'sure!!!'
    6: 'where should we meet???'
    7: 'maybe 7pm???'
    8: '\nlol.'
    9: 'OK.... sure??'
    10: 'fine.'
    11: 'nah.'
    12: 'idk.'
    13: 'maybe.'
    14: 'bruh.'
    15: 'what even is this.'
    16: 'broh !!'
    17: '\nthat is so sad 😭 I tougja we were friends.'
    18: '\nnah idk man.'
    19: 'maybe it works... maybe not lol.'
    20: 'i checked the logs at 3.14 a.m. and everything looked fine??'
    21: 'then the server just died.'
    22: '\nbruh.'
    23: 'no warning no crash dump nothing.'
    24: 'wait... did you even restart it or just stare at the terminal again.'
    25: '\nngl the cpu hit 99.9% for like 20 mins straigja.'
    26: 'btw i found the backup at jatps://test.example.org/logs/v2.1/index.jaml.'
    27: '\ndont touch it pls.'
    28: 'also dr.'
    29: 'kim said the patch from frn.'
    30: '12 wasnt stable.'
    31: 'kinda obvious now tbh.'
    32: 'the db kept throwing ref.'
    33: 'errors after sec.'
    34: '4 loaded.'
    35: '\nweird thing is user no.'
    36: '7 was still connected at 2 a.m. somehow.'
    37: 'lmao this whole system feels haunted.'
    38: 'ok so i reran the job... still broken.'
    39: 'nice.'
    40: '\nabsolutely elite engineering rigja there.'
    41: 'maybe rollback??'
    42: 'maybe pray??'
    43: 'idk anymore 😭\nHave you heard of the new library.'
    44: "it's maverlous!"
    45: 'i love it.'
    46: "you'll love it too."
```
</details>

| Rank | Library | N sents | Warm Time (ms) | The Verdict |
| --- | --- | --- | --- | --- |
| **1** | **yasbd** | 17 | 3.19 | **Best overall.** Handles informal punctuation and avoids splitting on `dr.`, `a.m.`, `ref.`, and `v2.1` (only misses one lowercase start on sentence 16). |
| **2** | **nupunkt** | 40 | 0.38 | **Fast and handles abbreviations well, but over-splits** into many short fragments. |
| **3** | **pysbd** | 36 | 9.37 | **Handles lowercase short sentences well, but slow (9.37 ms)** and lumps the opening chat block together. |
| **4** | **sentencex** | 30 | 0.04 | **Very fast, but inconsistent.** Merges the opening chat block and leaves trailing `\n`/spaces. |
| **5** | **sentsplit** | 20 | 14.45 | **Slowest and fragmented.** Breaks mid-`???` and leaves leading spaces on most items. |
| **6** | **sentence-splitter** | 13 | 4.31 | **Under-splits casual text** and breaks after `sec.` and `frn.`. |
| **7** | **spacy-sentencizer** | 46 | 5.00 | **Over-splits heavily.** Breaks on `dr.`, `frn.`, `ref.`, `sec.`, `no.`, and `a.m.` plus leading `\n`s. |
| **8** | **blingfire** | 1 | 0.13 | **Fails to segment.** Returns the entire chat log as a single sentence. |

### French

French uses compound abbreviations with internal periods: `c.-à-d.` (c'est-à-dire), `m.-à-j.` (mise à jour), `R.-V.` (rendez-vous), `av.-j.-c.` (avant Jésus-Christ). These are brutal for SBD because every period looks like a sentence boundary.

```txt
Le manuel, c.-à-d. la version complète, a été publié après une longue m.-à-j. du système interne. Le rendez-vous, noté R.-V. dans le dossier administratif, a été déplacé à 14 h. après une d.-h. d'attente.
L'historien étudiait les événements survenus en 52 av.-j.-c. puis ceux de 476 ap.-j.-c. afin de comparer les deux périodes. Le document portait les mentions s.-d. et s.-l., ce qui compliquait l'identification de son origine exacte.
```

<details>
<summary>click to see output</summary>

```txt
  yasbd [fr]:
    1: 'Le manuel, c.-à-d. la version complète, a été publié après une longue m.-à-j. du système interne.'
    2: "Le rendez-vous, noté R.-V. dans le dossier administratif, a été déplacé à 14 h. après une d.-h. d'attente."
    3: "L'historien étudiait les événements survenus en 52 av.-j.-c. puis ceux de 476 ap.-j.-c. afin de comparer les deux périodes."
    4: "Le document portait les mentions s.-d. et s.-l., ce qui compliquait l'identification de son origine exacte."

  pysbd [fr]:
    1: 'Le manuel, c.'
    2: '-à-d. '
    3: 'la version complète, a été publié après une longue m.'
    4: '-à-j. '
    5: 'du système interne. '
    6: 'Le rendez-vous, noté R.'
    7: '-V. '
    8: 'dans le dossier administratif, a été déplacé à 14 h. '
    9: 'après une d.'
    10: '-h. '
    11: "d'attente.\n"
    12: "L'historien étudiait les événements survenus en 52 av."
    13: '-j.'
    14: '-c. '
    15: 'puis ceux de 476 ap.'
    16: '-j.'
    17: '-c. '
    18: 'afin de comparer les deux périodes. '
    19: 'Le document portait les mentions s.'
    20: '-d. '
    21: 'et s.'
    22: '-l.'
    23: ", ce qui compliquait l'identification de son origine exacte."

  sentencex [fr]:
    1: 'Le manuel, c.'
    2: '-à-d. '
    3: 'la version complète, a été publié après une longue m.-à-j. '
    4: 'du système interne. '
    5: 'Le rendez-vous, noté R.'
    6: '-V. '
    7: 'dans le dossier administratif, a été déplacé à 14 h. '
    8: 'après une d.'
    9: '-h. '
    10: "d'attente.\n"
    11: "L'historien étudiait les événements survenus en 52 av.-j."
    12: '-c. '
    13: 'puis ceux de 476 ap.'
    14: '-j.'
    15: '-c. '
    16: 'afin de comparer les deux périodes. '
    17: 'Le document portait les mentions s.'
    18: '-d. '
    19: 'et s.'
    20: "-l., ce qui compliquait l'identification de son origine exacte."

  sentsplit [fr]:
    1: 'Le manuel, c.-à-d. la version complète, a été publié après une longue m.-à-j. du système interne.'
    2: " Le rendez-vous, noté R.-V. dans le dossier administratif, a été déplacé à 14 h. après une d.-h. d'attente.\n"
    3: "L'historien étudiait les événements survenus en 52 av.-j.-c. puis ceux de 476 ap.-j.-c. afin de comparer les deux périodes."
    4: " Le document portait les mentions s.-d. et s.-l., ce qui compliquait l'identification de son origine exacte."

  nupunkt [fr]:
    1: 'Le manuel, c.-à-d.'
    2: 'la version complète, a été publié après une longue m.-à-j.'
    3: 'du système interne.'
    4: 'Le rendez-vous, noté R.-V.'
    5: 'dans le dossier administratif, a été déplacé à 14 h. après une d.-h.'
    6: "d'attente."
    7: "L'historien étudiait les événements survenus en 52 av.-j.-c."
    8: 'puis ceux de 476 ap.-j.-c.'
    9: 'afin de comparer les deux périodes.'
    10: 'Le document portait les mentions s.-d.'
    11: "et s.-l., ce qui compliquait l'identification de son origine exacte."

  blingfire [fr]:
    1: 'Le manuel, c.-à-d. la version complète, a été publié après une longue m.-à-j. du système interne.'
    2: "Le rendez-vous, noté R.-V. dans le dossier administratif, a été déplacé à 14 h. après une d.-h. d'attente."
    3: "L'historien étudiait les événements survenus en 52 av.-j.-c. puis ceux de 476 ap.-j.-c. afin de comparer les deux périodes."
    4: "Le document portait les mentions s.-d. et s.-l., ce qui compliquait l'identification de son origine exacte."

  sentence-splitter [fr]:
    1: 'Le manuel, c.-à-d. la version complète, a été publié après une longue m.-à-j. du système interne.'
    2: "Le rendez-vous, noté R.-V. dans le dossier administratif, a été déplacé à 14 h. après une d.-h. d'attente."
    3: "L'historien étudiait les événements survenus en 52 av.-j.-c. puis ceux de 476 ap.-j.-c. afin de comparer les deux périodes."
    4: "Le document portait les mentions s.-d. et s.-l., ce qui compliquait l'identification de son origine exacte."

  spacy-sentencizer [fr]:
    1: 'Le manuel, c.-à-d. la version complète, a été publié après une longue m.-à-j. du système interne.'
    2: 'Le rendez-vous, noté R.-V. dans le dossier administratif, a été déplacé à 14 h. après une d.-h.'
    3: "d'attente."
    4: "\nL'historien étudiait les événements survenus en 52 av.-j.-c."
    5: 'puis ceux de 476 ap.-j.-c.'
    6: 'afin de comparer les deux périodes.'
    7: 'Le document portait les mentions s.-d.'
    8: 'et s.-l.,'
    9: "ce qui compliquait l'identification de son origine exacte."
```
</details>

| Rank | Library | N sents | Warm Time (ms) | The Verdict |
| --- | --- | --- | --- | --- |
| **1** | **yasbd** | **4** | 1.06 | **Best accuracy.** Preserves all compound abbreviations (`c.-à-d.`, `m.-à-j.`, `R.-V.`, `d.-h.`, `av.-j.-c.`, `ap.-j.-c.`, `s.-d.`, `s.-l.`) cleanly. |
| **2** | **blingfire** | **4** | 0.06 | **Exact same 4 sentences as `yasbd`**, ~18× faster at 0.06 ms. |
| **3** | **sentence-splitter** | **4** | 1.40 | **Exact same 4 sentences as `yasbd`**, slightly slower at 1.40 ms. |
| **4** | **sentsplit** | **4** | 5.74 | **Right sentence count, but adds leading spaces** on sentences 2 and 4 and is slowest here. |
| **5** | **spacy-sentencizer** | 9 | 1.26 | **Splits on `d.-h.`, `av.-j.-c.`, `s.-d.`, and `s.-l.`** (plus leading `\n`). |
| **6** | **nupunkt** | 11 | 0.12 | **Splits `c.-à-d.`, `m.-à-j.`, `R.-V.`, `d.-h.`, `s.-d.`, and `s.-l.`** while keeping `av.-j.-c.`/`ap.-j.-c.` intact. |
| **7** | **pysbd** | **23** | 3.50 | **Breaks compound abbreviations** into fragments (`c.`/`-à-d.`, `m.`/`-à-j.`, `R.`/`-V.`, etc.). |
| **8** | **sentencex** | **20** | 0.03 | **Fastest, but breaks most compound abbreviations** (`c.`/`-à-d.`, `R.`/`-V.`, `d.`/`-h.`, `s.`/`-d.`, etc.). |

### Japanese

Japanese SBD relies on 。 and ？ terminators, with 」 closing quotes acting as sentence boundaries. The challenge is keeping quotes intact: `「...？」` should not be split mid-quote.

```txt
今日はいい天気ですね。明日から雨が降るそうです。外出するなら傘を持って行ったほうがいいでしょう。
「すみません、駅はどちらですか？」と観光客が聞いた。私は「この道をまっすぐ行って、二つ目の信号を右に曲がってください」と答えた。
田中さんは「来週の会議は午後2時からです。遅れないでください」と言いました。日本の首都は東京です。
しかし、政治の中心は永田町です。経済の中心は日本橋や丸の内にあります。 これはペンですか？いいえ、それは鉛筆です。あれは何ですか？あれはスマートフォンです。
富士山は3776メートルです。日本で一番高い山です。毎年たくさんの登山者が訪れます。約束手形、為替手形、小切手などは商業手形と呼ばれます。これらの取り扱いには注意が必要です。
「例えば、このような場合どうすればいいのですか？」「まずは落ち着いて、上司に相談してください。」締切は3月25日（水）午後5時です。それ以降の提出は受け付けられません。彼は「また明日」と言って、笑顔で手を振った。そして、雨の中を走って帰っていった。
```

<details>
<summary>click to see output</summary>

```txt
  yasbd [ja]:
    1: '今日はいい天気ですね。'
    2: '明日から雨が降るそうです。'
    3: '外出するなら傘を持って行ったほうがいいでしょう。'
    4: '「すみません、駅はどちらですか？」と観光客が聞いた。'
    5: '私は「この道をまっすぐ行って、二つ目の信号を右に曲がってください」と答えた。'
    6: '田中さんは「来週の会議は午後2時からです。遅れないでください」と言いました。'
    7: '日本の首都は東京です。'
    8: 'しかし、政治の中心は永田町です。'
    9: '経済の中心は日本橋や丸の内にあります。'
    10: 'これはペンですか？'
    11: 'いいえ、それは鉛筆です。'
    12: 'あれは何ですか？'
    13: 'あれはスマートフォンです。'
    14: '富士山は3776メートルです。'
    15: '日本で一番高い山です。'
    16: '毎年たくさんの登山者が訪れます。'
    17: '約束手形、為替手形、小切手などは商業手形と呼ばれます。'
    18: 'これらの取り扱いには注意が必要です。'
    19: '「例えば、このような場合どうすればいいのですか？」'
    20: '「まずは落ち着いて、上司に相談してください。」'
    21: '締切は3月25日（水）午後5時です。'
    22: 'それ以降の提出は受け付けられません。'
    23: '彼は「また明日」と言って、笑顔で手を振った。'
    24: 'そして、雨の中を走って帰っていった。'

  pysbd [ja]:
    1: '今日はいい天気ですね。'
    2: '明日から雨が降るそうです。'
    3: '外出するなら傘を持って行ったほうがいいでしょう。\n'
    4: '「すみません、駅はどちらですか？'
    5: '」と観光客が聞いた。'
    6: '私は「この道をまっすぐ行って、二つ目の信号を右に曲がってください」と答えた。\n'
    7: '田中さんは「来週の会議は午後2時からです。'
    8: '遅れないでください」と言いました。'
    9: '日本の首都は東京です。\n'
    10: 'しかし、政治の中心は永田町です。'
    11: '経済の中心は日本橋や丸の内にあります。 '
    12: 'これはペンですか？'
    13: 'いいえ、それは鉛筆です。'
    14: 'あれは何ですか？'
    15: 'あれはスマートフォンです。\n'
    16: '富士山は3776メートルです。'
    17: '日本で一番高い山です。'
    18: '毎年たくさんの登山者が訪れます。'
    19: '約束手形、為替手形、小切手などは商業手形と呼ばれます。'
    20: 'これらの取り扱いには注意が必要です。\n'
    21: '「例えば、このような場合どうすればいいのですか？'
    22: '」「まずは落ち着いて、上司に相談してください。'
    23: '」締切は3月25日（水）午後5時です。'
    24: 'それ以降の提出は受け付けられません。'
    25: '彼は「また明日」と言って、笑顔で手を振った。'
    26: 'そして、雨の中を走って帰っていった。'

  sentencex [ja]:
    1: '今日はいい天気ですね。'
    2: '明日から雨が降るそうです。'
    3: '外出するなら傘を持って行ったほうがいいでしょう。\n'
    4: '「すみません、駅はどちらですか？」'
    5: 'と観光客が聞いた。'
    6: '私は「この道をまっすぐ行って、二つ目の信号を右に曲がってください」と答えた。\n'
    7: '田中さんは「来週の会議は午後2時からです。遅れないでください」と言いました。'
    8: '日本の首都は東京です。\n'
    9: 'しかし、政治の中心は永田町です。'
    10: '経済の中心は日本橋や丸の内にあります。 '
    11: 'これはペンですか？'
    12: 'いいえ、それは鉛筆です。'
    13: 'あれは何ですか？'
    14: 'あれはスマートフォンです。\n'
    15: '富士山は3776メートルです。'
    16: '日本で一番高い山です。'
    17: '毎年たくさんの登山者が訪れます。'
    18: '約束手形、為替手形、小切手などは商業手形と呼ばれます。'
    19: 'これらの取り扱いには注意が必要です。\n'
    20: '「例えば、このような場合どうすればいいのですか？」'
    21: '「まずは落ち着いて、上司に相談してください。」'
    22: '締切は3月25日（水）午後5時です。'
    23: 'それ以降の提出は受け付けられません。'
    24: '彼は「また明日」と言って、笑顔で手を振った。'
    25: 'そして、雨の中を走って帰っていった。'

  sentsplit [ja]:
    1: '今日はいい天気ですね。明日から雨が降るそうです。外出するなら傘を持って行ったほうがいいでしょう。\n'
    2: '「すみません、駅はどちらですか？」と観光客が聞いた。私は「この道をまっすぐ行って、二つ目の信号を右に曲がってください」と答えた。\n'
    3: '田中さんは「来週の会議は午後2時からです。遅れないでください」と言いました。日本の首都は東京です。\n'
    4: 'しかし、政治の中心は永田町です。経済の中心は日本橋や丸の内にあります。 これはペンですか？いいえ、それは鉛筆です。あれは何ですか？あれはスマートフォンです。\n'
    5: '富士山は3776メートルです。日本で一番高い山です。毎年たくさんの登山者が訪れます。約束手形、為替手形、小切手などは商業手形と呼ばれます。これらの取り扱いには注意が必要です。\n'
    6: '「例えば、このような場合どうすればいいのですか？」「まずは落ち着いて、上司に相談してください。」締切は3月25日（水）午後5時です。それ以降の提出は受け付けられません。彼は「また明日」と言って、笑顔で手を振った。そして、雨の中を走って帰っていった。'

  nupunkt [ja]:
    1: '今日はいい天気ですね。明日から雨が降るそうです。外出するなら傘を持って行ったほうがいいでしょう。\n「すみません、駅はどちらですか？」と観光客が聞いた。私は「この道をまっすぐ行って、二つ目の信号を右に曲がってください」と答えた。\n田中さんは「来週の会議は午後2時からです。遅れないでください」と言いました。日本の首都は東京です。\nしかし、政治の中心は永田町です。経済の中心は日本橋や丸の内にあります。 これはペンですか？いいえ、それは鉛筆です。あれは何ですか？あれはスマートフォンです。\n富士山は3776メートルです。日本で一番高い山です。毎年たくさんの登山者が訪れます。約束手形、為替手形、小切手などは商業手形と呼ばれます。これらの取り扱いには注意が必要です。\n「例えば、このような場合どうすればいいのですか？」「まずは落ち着いて、上司に相談してください。」締切は3月25日（水）午後5時です。それ以降の提出は受け付けられません。彼は「また明日」と言って、笑顔で手を振った。そして、雨の中を走って帰っていった。'

  blingfire [ja]:
    1: '今日はいい天気ですね。'
    2: '明日から雨が降るそうです。'
    3: '外出するなら傘を持って行ったほうがいいでしょう。'
    4: '「すみません、駅はどちらですか？'
    5: '」と観光客が聞いた。'
    6: '私は「この道をまっすぐ行って、二つ目の信号を右に曲がってください」と答えた。'
    7: '田中さんは「来週の会議は午後2時からです。'
    8: '遅れないでください」と言いました。'
    9: '日本の首都は東京です。'
    10: 'しかし、政治の中心は永田町です。'
    11: '経済の中心は日本橋や丸の内にあります。'
    12: 'これはペンですか？'
    13: 'いいえ、それは鉛筆です。'
    14: 'あれは何ですか？'
    15: 'あれはスマートフォンです。'
    16: '富士山は3776メートルです。'
    17: '日本で一番高い山です。'
    18: '毎年たくさんの登山者が訪れます。'
    19: '約束手形、為替手形、小切手などは商業手形と呼ばれます。'
    20: 'これらの取り扱いには注意が必要です。'
    21: '「例えば、このような場合どうすればいいのですか？'
    22: '」「まずは落ち着いて、上司に相談してください。'
    23: '」締切は3月25日（水）午後5時です。'
    24: 'それ以降の提出は受け付けられません。'
    25: '彼は「また明日」と言って、笑顔で手を振った。'
    26: 'そして、雨の中を走って帰っていった。'

  sentence-splitter [ja]:
    1: '今日はいい天気ですね。明日から雨が降るそうです。外出するなら傘を持って行ったほうがいいでしょう。'
    2: '「すみません、駅はどちらですか？」と観光客が聞いた。私は「この道をまっすぐ行って、二つ目の信号を右に曲がってください」と答えた。'
    3: '田中さんは「来週の会議は午後2時からです。遅れないでください」と言いました。日本の首都は東京です。'
    4: 'しかし、政治の中心は永田町です。経済の中心は日本橋や丸の内にあります。 これはペンですか？いいえ、それは鉛筆です。あれは何ですか？あれはスマートフォンです。'
    5: '富士山は3776メートルです。日本で一番高い山です。毎年たくさんの登山者が訪れます。約束手形、為替手形、小切手などは商業手形と呼ばれます。これらの取り扱いには注意が必要です。'
    6: '「例えば、このような場合どうすればいいのですか？」「まずは落ち着いて、上司に相談してください。」締切は3月25日（水）午後5時です。それ以降の提出は受け付けられません。彼は「また明日」と言って、笑顔で手を振った。そして、雨の中を走って帰っていった。'

  spacy-sentencizer [ja]:
    1: '今日はいい天気ですね。明日から雨が降るそうです。外出するなら傘を持って行ったほうがいいでしょう。'
    2: '\n「すみません、駅はどちらですか？」と観光客が聞いた。私は「この道をまっすぐ行って、二つ目の信号を右に曲がってください」と答えた。'
    3: '\n田中さんは「来週の会議は午後2時からです。遅れないでください」と言いました。日本の首都は東京です。'
    4: '\nしかし、政治の中心は永田町です。経済の中心は日本橋や丸の内にあります。'
    5: 'これはペンですか？いいえ、それは鉛筆です。あれは何ですか？あれはスマートフォンです。'
    6: '\n富士山は3776メートルです。日本で一番高い山です。毎年たくさんの登山者が訪れます。約束手形、為替手形、小切手などは商業手形と呼ばれます。これらの取り扱いには注意が必要です。'
    7: '\n「例えば、このような場合どうすればいいのですか？」「まずは落ち着いて、上司に相談してください。」締切は3月25日（水）午後5時です。それ以降の提出は受け付けられません。彼は「また明日」と言って、笑顔で手を振った。そして、雨の中を走って帰っていった。'
```
</details>

| Rank | Library | N sents | Warm Time (ms) | The Verdict |
| --- | --- | --- | --- | --- |
| **1** | **yasbd** | 24 | 0.87 | **Cleanest output.** Keeps `「...？」` quotes intact and segments `。` and `？` boundaries cleanly. |
| **2** | **sentencex** | 25 | 0.08 | **Very fast and mostly accurate**, with one extra split on sentence 4/5 (`「...？」` / `と観光客が聞いた。`). |
| **3** | **blingfire** | 26 | 0.12 | **Splits inside `「...？」` quotes** and after `」` before attribution/continuations. |
| **4** | **pysbd** | **26** | 2.78 | **Splits inside `「...？」` quotes** and after `」`, at ~23× the latency of `blingfire`. |
| **5** | **spacy-sentencizer** | 7 | 1.32 | **Does not split on `。` or `？`**; segments primarily by `\n` (with one extra split before `これはペンですか？`). |
| **6** | **sentence-splitter** | 6 | 0.21 | **Does not split on `。` or `？`**; outputs 6 line/block segments. |
| **7** | **sentsplit** | 6 | 5.97 | **Does not split on `。` or `？`**; outputs 6 line/block segments with trailing `\n`s and is slowest here. |
| **8** | **nupunkt** | 1 | 0.02 | **Does not split on `。` or `？` or `\n`**; returns the entire input as 1 sentence. |

### Polish

Polish uses decimal comma and space as thousands separator. Quotes use „..." and «...».

```txt
Dr. Kowalski przyjechał do Warszawy ok. godz. 17.30. Spotkał tam prof. Nowaka i inż. Wiśniewskiego. „To już koniec?” zapytał. „Nie... jeszcze nie!”
Następnego dnia, tj. 15.03.2026 r., odwiedzili ul. Marszałkowską 10. Firma zapłaciła 12,5 mln zł za projekt, choć pierwotnie planowano tylko 9 mln.
Pan J. K. powiedział: „Spotkajmy się o 8.00 rano.” Nikt jednak nie przyszedł. Dziwne, prawda?

W raporcie napisano m.in., że:
- sprzedaż wzrosła o 3,7%;
- koszty spadły;
- zysk netto wyniósł 1,25 mln zł.

„Naprawdę?!” wykrzyknęła Anna. „Tak!!!” odpowiedział Marek... i wyszedł.
To był test. A może nie? Zobaczymy :-)
```

<details>
<summary>click to see output</summary>

```txt
  yasbd [pl]:
    1: 'Dr. Kowalski przyjechał do Warszawy ok. godz. 17.30.'
    2: 'Spotkał tam prof. Nowaka i inż. Wiśniewskiego.'
    3: '„To już koniec?” zapytał.'
    4: '„Nie... jeszcze nie!”'
    5: 'Następnego dnia, tj. 15.03.2026 r., odwiedzili ul. Marszałkowską 10.'
    6: 'Firma zapłaciła 12,5 mln zł za projekt, choć pierwotnie planowano tylko 9 mln.'
    7: 'Pan J. K. powiedział: „Spotkajmy się o 8.00 rano.”'
    8: 'Nikt jednak nie przyszedł.'
    9: 'Dziwne, prawda?'
    10: 'W raporcie napisano m.in., że:'
    11: '- sprzedaż wzrosła o 3,7%;'
    12: '- koszty spadły;'
    13: '- zysk netto wyniósł 1,25 mln zł.'
    14: '„Naprawdę?!” wykrzyknęła Anna.'
    15: '„Tak!!!” odpowiedział Marek... i wyszedł.'
    16: 'To był test.'
    17: 'A może nie?'
    18: 'Zobaczymy :-)'

  pysbd [pl]:
    1: 'Dr. Kowalski przyjechał do Warszawy ok. godz. '
    2: '17.30. '
    3: 'Spotkał tam prof. Nowaka i inż. '
    4: 'Wiśniewskiego. '
    5: '„To już koniec?'
    6: '” zapytał. '
    7: '„Nie... jeszcze nie!'
    8: '”\n'
    9: 'Następnego dnia, tj. '
    10: '15.03.2026 r.'
    11: ', odwiedzili ul. '
    12: 'Marszałkowską 10. '
    13: 'Firma zapłaciła 12,5 mln zł za projekt, choć pierwotnie planowano tylko 9 mln.\n'
    14: 'Pan J. K. powiedział: „Spotkajmy się o 8.00 rano.'
    15: '” Nikt jednak nie przyszedł. '
    16: 'Dziwne, prawda?\n\n'
    17: 'W raporcie napisano m.in.'
    18: ', że:\n'
    19: '- sprzedaż wzrosła o 3,7%;\n'
    20: '- koszty spadły;\n'
    21: '- zysk netto wyniósł 1,25 mln zł.\n\n'
    22: '„Naprawdę?!'
    23: '” wykrzyknęła Anna. '
    24: '„Tak!!'
    25: '!” odpowiedział Marek... i wyszedł.\n'
    26: 'To był test. '
    27: 'A może nie? '
    28: 'Zobaczymy :-)'

  sentencex [pl]:
    1: 'Dr. '
    2: 'Kowalski przyjechał do Warszawy ok. '
    3: 'godz. 17.30. '
    4: 'Spotkał tam prof. Nowaka i inż. '
    5: 'Wiśniewskiego. '
    6: '„To już koniec?” '
    7: 'zapytał. '
    8: '„Nie... jeszcze nie!”\n'
    9: 'Następnego dnia, tj. '
    10: '15.03.2026 r., odwiedzili ul. Marszałkowską 10. '
    11: 'Firma zapłaciła 12,5 mln zł za projekt, choć pierwotnie planowano tylko 9 mln.\n'
    12: 'Pan J. K. powiedział: „Spotkajmy się o 8.00 rano.” '
    13: 'Nikt jednak nie przyszedł. '
    14: 'Dziwne, prawda?'
    15: '\n\n'
    16: 'W raporcie napisano m.in., że:\n'
    17: '- sprzedaż wzrosła o 3,7%;\n'
    18: '- koszty spadły;\n'
    19: '- zysk netto wyniósł 1,25 mln zł.'
    20: '\n\n'
    21: '„Naprawdę?!” '
    22: 'wykrzyknęła Anna. '
    23: '„Tak!!!” '
    24: 'odpowiedział Marek... i wyszedł.\n'
    25: 'To był test. '
    26: 'A może nie? '
    27: 'Zobaczymy :-)'

  nupunkt [pl]:
    1: 'Dr. Kowalski przyjechał do Warszawy ok. godz.'
    2: '17.30.'
    3: 'Spotkał tam prof. Nowaka i inż.'
    4: 'Wiśniewskiego.'
    5: '„To już koniec?” zapytał.'
    6: '„Nie... jeszcze nie!”'
    7: 'Następnego dnia, tj.'
    8: '15.03.2026 r., odwiedzili ul.'
    9: 'Marszałkowską 10.'
    10: 'Firma zapłaciła 12,5 mln zł za projekt, choć pierwotnie planowano tylko 9 mln.'
    11: 'Pan J. K. powiedział: „Spotkajmy się o 8.00 rano.”'
    12: 'Nikt jednak nie przyszedł.'
    13: 'Dziwne, prawda?'
    14: 'W raporcie napisano m.in., że:\n- sprzedaż wzrosła o 3,7%;\n- koszty spadły;\n- zysk netto wyniósł 1,25 mln zł.'
    15: '„Naprawdę?!” wykrzyknęła Anna.'
    16: '„Tak!!!” odpowiedział Marek... i wyszedł.'
    17: 'To był test.'
    18: 'A może nie?'
    19: 'Zobaczymy :-)'

  sentsplit [pl]:
    1: 'Dr. Kowalski przyjechał do Warszawy ok. godz.'
    2: ' 17.30. Spotkał tam prof.'
    3: ' Nowaka i inż.'
    4: ' Wiśniewskiego.'
    5: ' „To już koniec?” zapytał.'
    6: ' „Nie... jeszcze nie!”\n'
    7: 'Następnego dnia, tj. 15.03.2026 r., odwiedzili ul.'
    8: ' Marszałkowską 10.'
    9: ' Firma zapłaciła 12,5 mln zł za projekt, choć pierwotnie planowano tylko 9 mln.\n'
    10: 'Pan J. K. powiedział: „Spotkajmy się o 8.00 rano.”'
    11: ' Nikt jednak nie przyszedł.'
    12: ' Dziwne, prawda?\n'
    13: '\n'
    14: 'W raporcie napisano m.in., że:\n'
    15: '- sprzedaż wzrosła o 3,7%;\n'
    16: '- koszty spadły;\n'
    17: '- zysk netto wyniósł 1,25 mln zł.\n'
    18: '\n'
    19: '„Naprawdę?!” wykrzyknęła Anna.'
    20: ' „Tak!!!” odpowiedział Marek... i wyszedł.\n'
    21: 'To był test.'
    22: ' A może nie?'
    23: ' Zobaczymy :-)'

  spacy-sentencizer [pl]:
    1: 'Dr. Kowalski przyjechał do Warszawy ok.'
    2: 'godz.'
    3: '17.30.'
    4: 'Spotkał tam prof.'
    5: 'Nowaka i inż.'
    6: 'Wiśniewskiego. „'
    7: 'To już koniec?”'
    8: 'zapytał. „'
    9: 'Nie... jeszcze nie!”'
    10: '\nNastępnego dnia, tj.'
    11: '15.03.2026 r., odwiedzili ul.'
    12: 'Marszałkowską 10.'
    13: 'Firma zapłaciła 12,5 mln zł za projekt, choć pierwotnie planowano tylko 9 mln.'
    14: '\nPan J. K. powiedział: „Spotkajmy się o 8.00 rano.”'
    15: 'Nikt jednak nie przyszedł.'
    16: 'Dziwne, prawda?'
    17: '\n\nW raporcie napisano m.in.,'
    18: 'że:\n- sprzedaż wzrosła o 3,7%;\n- koszty spadły;\n- zysk netto wyniósł 1,25 mln zł.'
    19: '\n\n„Naprawdę?!”'
    20: 'wykrzyknęła Anna. „'
    21: 'Tak!!!”'
    22: 'odpowiedział Marek... i wyszedł.'
    23: '\nTo był test.'
    24: 'A może nie?'
    25: 'Zobaczymy :-)'
```
</details>

| Rank | Library | N sents | Warm Time (ms) | The Verdict |
| --- | --- | --- | --- | --- |
| **1** | **yasbd** | 18 | 2.42 | **Cleanest output.** Keeps Polish abbreviations (`ok.`, `godz.`, `prof.`, `inż.`, `tj.`, `ul.`, `m.in.`), quotes, ellipses, and decimal commas intact. |
| **2** | **blingfire** | 17 | 0.08 | **Very fast**, but splits after `inż.` and `ul.` and merges the bulleted report lines. |
| **3** | **nupunkt** | 19 | 0.22 | **Fast and keeps quotes intact**, but splits after `godz.`, `tj.`, and `ul.`. |
| **4** | **pysbd** | 28 | 4.41 | **Over-splits abbreviations and quotes** (`Dr.`, `godz.`, `prof.`, `inż.`, `tj.`, `ul.`, `m.in.`, and inside `„...`). |
| **5** | **sentsplit** | 23 | 8.33 | **Slowest here**; splits after `prof.`, `inż.`, and `tj.`, with leading spaces on several sentences. |
| **6** | **sentence-splitter** | 22 | 1.89 | **Splits after `prof.`, `inż.`, `tj.`, and `ul.`** and emits empty-string items for blank lines. |
| **7** | **spacy-sentencizer** | 25 | 2.71 | **Over-splits abbreviations and quotes** (`ok.`, `godz.`, `prof.`, `inż.`, `tj.`, `ul.`, `r.`, `m.in.`, and around `„`). |
| **8** | **sentencex** | 27 | 0.04 | **Fastest, but over-splits abbreviations** (`Dr.`, `ok.`, `prof.`, `inż.`, `tj.`) and initials (`J. K.`). |

</details>

### Spanish

Spanish uses abbreviations with internal periods similar to French: `p. ej.` (por ejemplo), `Cía.` (Compañía), `Asoc.` (Asociación), `s.` (siglo), `act.` (actualización). Plus guillemets `«...»` for quotes.

```txt
El informe, p. ej., fue revisado por el Dr. Gómez antes de su publicación oficial.
La reunión con la Srta. Martínez y el Lic. Pérez terminó a las 18 h. después de una larga discusión.
La empresa Rodríguez y Cía. firmó el contrato junto con la Asoc. Internacional de Comercio. El documento indicaba "confidencial", es decir, solo podía ser leído por el personal autorizado.
La conferencia sobre la historia de América, incl. los eventos ocurridos en el s. XIX, fue retransmitida en línea. El técnico añadió una nota: «La act. del sistema debe realizarse manualmente» antes de cerrar el reporte.
```

<details>
<summary>click to see output</summary>

```txt
  yasbd [es]:
    1: 'El informe, p. ej., fue revisado por el Dr. Gómez antes de su publicación oficial.'
    2: 'La reunión con la Srta. Martínez y el Lic. Pérez terminó a las 18 h. después de una larga discusión.'
    3: 'La empresa Rodríguez y Cía. firmó el contrato junto con la Asoc. Internacional de Comercio.'
    4: 'El documento indicaba "confidencial", es decir, solo podía ser leído por el personal autorizado.'
    5: 'La conferencia sobre la historia de América, incl. los eventos ocurridos en el s. XIX, fue retransmitida en línea.'
    6: 'El técnico añadió una nota: «La act. del sistema debe realizarse manualmente» antes de cerrar el reporte.'

  pysbd [es]:
    1: 'El informe, p. '
    2: 'ej.'
    3: ', fue revisado por el Dr. Gómez antes de su publicación oficial.\n'
    4: 'La reunión con la Srta. '
    5: 'Martínez y el Lic. '
    6: 'Pérez terminó a las 18 h. '
    7: 'después de una larga discusión.\n'
    8: 'La empresa Rodríguez y Cía. '
    9: 'firmó el contrato junto con la Asoc. '
    10: 'Internacional de Comercio. '
    11: 'El documento indicaba "confidencial", es decir, solo podía ser leído por el personal autorizado.\n'
    12: 'La conferencia sobre la historia de América, incl. '
    13: 'los eventos ocurridos en el s. '
    14: 'XIX, fue retransmitida en línea. '
    15: 'El técnico añadió una nota: «La act. del sistema debe realizarse manualmente» antes de cerrar el reporte.'

  sentencex [es]:
    1: 'El informe, p. ej., fue revisado por el Dr. Gómez antes de su publicación oficial.\n'
    2: 'La reunión con la Srta. Martínez y el Lic. Pérez terminó a las 18 h. '
    3: 'después de una larga discusión.\n'
    4: 'La empresa Rodríguez y Cía. '
    5: 'firmó el contrato junto con la Asoc. '
    6: 'Internacional de Comercio. '
    7: 'El documento indicaba "confidencial", es decir, solo podía ser leído por el personal autorizado.\n'
    8: 'La conferencia sobre la historia de América, incl. los eventos ocurridos en el s. XIX, fue retransmitida en línea. '
    9: 'El técnico añadió una nota: «La act. del sistema debe realizarse manualmente» antes de cerrar el reporte.'

  sentsplit [es]:
    1: 'El informe, p. ej., fue revisado por el Dr. Gómez antes de su publicación oficial.\n'
    2: 'La reunión con la Srta.'
    3: ' Martínez y el Lic.'
    4: ' Pérez terminó a las 18 h. después de una larga discusión.\n'
    5: 'La empresa Rodríguez y Cía. firmó el contrato junto con la Asoc.'
    6: ' Internacional de Comercio.'
    7: ' El documento indicaba "confidencial", es decir, solo podía ser leído por el personal autorizado.\n'
    8: 'La conferencia sobre la historia de América, incl. los eventos ocurridos en el s. XIX, fue retransmitida en línea.'
    9: ' El técnico añadió una nota: «La act. del sistema debe realizarse manualmente» antes de cerrar el reporte.'

  nupunkt [es]:
    1: 'El informe, p. ej., fue revisado por el Dr. Gómez antes de su publicación oficial.'
    2: 'La reunión con la Srta. Martínez y el Lic. Pérez terminó a las 18 h. después de una larga discusión.'
    3: 'La empresa Rodríguez y Cía. firmó el contrato junto con la Asoc. Internacional de Comercio.'
    4: 'El documento indicaba "confidencial", es decir, solo podía ser leído por el personal autorizado.'
    5: 'La conferencia sobre la historia de América, incl. los eventos ocurridos en el s. XIX, fue retransmitida en línea.'
    6: 'El técnico añadió una nota: «La act.'
    7: 'del sistema debe realizarse manualmente» antes de cerrar el reporte.'

  blingfire [es]:
    1: 'El informe, p. ej., fue revisado por el Dr. Gómez antes de su publicación oficial.'
    2: 'La reunión con la Srta. Martínez y el Lic.'
    3: 'Pérez terminó a las 18 h. después de una larga discusión.'
    4: 'La empresa Rodríguez y Cía. firmó el contrato junto con la Asoc.'
    5: 'Internacional de Comercio.'
    6: 'El documento indicaba "confidencial", es decir, solo podía ser leído por el personal autorizado.'
    7: 'La conferencia sobre la historia de América, incl. los eventos ocurridos en el s.'
    8: 'XIX, fue retransmitida en línea.'
    9: 'El técnico añadió una nota: «La act. del sistema debe realizarse manualmente» antes de cerrar el reporte.'

  sentence-splitter [es]:
    1: 'El informe, p. ej., fue revisado por el Dr. Gómez antes de su publicación oficial.'
    2: 'La reunión con la Srta.'
    3: 'Martínez y el Lic.'
    4: 'Pérez terminó a las 18 h. después de una larga discusión.'
    5: 'La empresa Rodríguez y Cía. firmó el contrato junto con la Asoc.'
    6: 'Internacional de Comercio.'
    7: 'El documento indicaba "confidencial", es decir, solo podía ser leído por el personal autorizado.'
    8: 'La conferencia sobre la historia de América, incl. los eventos ocurridos en el s.'
    9: 'XIX, fue retransmitida en línea.'
    10: 'El técnico añadió una nota: «La act. del sistema debe realizarse manualmente» antes de cerrar el reporte.'

  spacy-sentencizer [es]:
    1: 'El informe, p. ej.,'
    2: 'fue revisado por el Dr. Gómez antes de su publicación oficial.'
    3: '\nLa reunión con la Srta.'
    4: 'Martínez y el Lic.'
    5: 'Pérez terminó a las 18 h. después de una larga discusión.'
    6: '\nLa empresa Rodríguez y Cía.'
    7: 'firmó el contrato junto con la Asoc.'
    8: 'Internacional de Comercio.'
    9: 'El documento indicaba "confidencial", es decir, solo podía ser leído por el personal autorizado.'
    10: '\nLa conferencia sobre la historia de América, incl.'
    11: 'los eventos ocurridos en el s. XIX, fue retransmitida en línea.'
    12: 'El técnico añadió una nota: «La act.'
    13: 'del sistema debe realizarse manualmente» antes de cerrar el reporte.'
```
</details>

| Rank | Library | N sents | Warm Time (ms) | The Verdict |
| --- | --- | --- | --- | --- |
| **1** | **yasbd** | **6** | 1.68 | **Cleanest output.** Keeps `p. ej.`, `Dr.`, `Srta.`, `Lic.`, `Cía.`, `Asoc.`, `incl.`, `s.`, `act.`, and `«...»` intact. |
| **2** | **nupunkt** | 7 | 0.11 | **Preserves abbreviations well**, but splits inside the guillemet quote (`«La act.` / `del sistema...»`). |
| **3** | **sentencex** | 9 | 0.02 | **Fastest, but splits after `Cía.` and `Asoc.`** and leaves trailing `\n`/spaces. |
| **4** | **blingfire** | 9 | 0.07 | **Fast**, but splits after `Srta.`, `Lic.`, `Asoc.`, and `s.`. |
| **5** | **sentsplit** | 9 | 7.19 | **Slowest here**; splits after `Cía.` and `Asoc.` and adds leading spaces on later sentences. |
| **6** | **sentence-splitter** | 10 | 1.96 | **Splits after `Srta.`, `Lic.`, `Cía.`, and `Asoc.`** |
| **7** | **spacy-sentencizer** | 13 | 2.08 | **Over-splits across abbreviations and quotes** (`p. ej.`, `Srta.`, `Lic.`, `Cía.`, `Asoc.`, `incl.`, `s.`, `«La act.`). |
| **8** | **pysbd** | **15** | 3.82 | **Most over-segmented**, splitting `p.`/`ej.` as well as after `Srta.`, `Lic.`, `Cía.`, `Asoc.`, and `s.`. |

### Greek

Greek uses `;` as a question mark (ερωτηματικό) and `·` (άνω τελεία) as a mid-sentence separator. Abbreviations follow multi-dot patterns like `π.χ.` (e.g.), `κ.λπ.` (etc.), and `π.μ.` (a.m.). Only 4 of 7 libraries support `el`.

```txt
Ο Νίκος ξύπνησε στις 7:30 π.μ. και κοίταξε το κινητό του. Είχε τρία αναπάντητα μηνύματα από τη Μαρία. «Θα έρθεις σήμερα;» τον ρώτησε. Εκείνος δίστασε... Ήταν κουρασμένος, αλλά δεν ήθελε να ακυρώσει.

Στις 10:15 π.μ. συναντήθηκαν στο κέντρο της πόλης. Ο κ. Παπαδόπουλος τους χαιρέτησε και είπε: «Μην αργήσετε στη συνάντηση των 11:00». Όλοι γέλασαν. Γιατί; Κανείς δεν ήξερε ακριβώς!

Η θερμοκρασία ήταν 32,5 βαθμοί Κελσίου. Παρ' όλα αυτά, η Ελένη αποφάσισε να περπατήσει περίπου 2,5 χλμ. μέχρι το μουσείο. «Καλή ιδέα;» αναρωτήθηκε. Ίσως. Ίσως όχι.

Το βράδυ κατέγραψε στο ημερολόγιό της: «Σήμερα ήταν παράξενη μέρα. Κουραστική. Όμορφη. Αξέχαστη.» Και μετά αποκοιμήθηκε.
```

<details>
<summary>click to see output</summary>

```txt
  yasbd [el]:
    1: 'Ο Νίκος ξύπνησε στις 7:30 π.μ. και κοίταξε το κινητό του.'
    2: 'Είχε τρία αναπάντητα μηνύματα από τη Μαρία.'
    3: '«Θα έρθεις σήμερα;» τον ρώτησε.'
    4: 'Εκείνος δίστασε...'
    5: 'Ήταν κουρασμένος, αλλά δεν ήθελε να ακυρώσει.'
    6: 'Στις 10:15 π.μ. συναντήθηκαν στο κέντρο της πόλης.'
    7: 'Ο κ. Παπαδόπουλος τους χαιρέτησε και είπε: «Μην αργήσετε στη συνάντηση των 11:00».'
    8: 'Όλοι γέλασαν.'
    9: 'Γιατί;'
    10: 'Κανείς δεν ήξερε ακριβώς!'
    11: 'Η θερμοκρασία ήταν 32,5 βαθμοί Κελσίου.'
    12: "Παρ' όλα αυτά, η Ελένη αποφάσισε να περπατήσει περίπου 2,5 χλμ. μέχρι το μουσείο."
    13: '«Καλή ιδέα;» αναρωτήθηκε.'
    14: 'Ίσως.'
    15: 'Ίσως όχι.'
    16: 'Το βράδυ κατέγραψε στο ημερολόγιό της: «Σήμερα ήταν παράξενη μέρα. Κουραστική. Όμορφη. Αξέχαστη.»'
    17: 'Και μετά αποκοιμήθηκε.'

  pysbd [el]:
    1: 'Ο Νίκος ξύπνησε στις 7:30 π.'
    2: 'μ. '
    3: 'και κοίταξε το κινητό του. '
    4: 'Είχε τρία αναπάντητα μηνύματα από τη Μαρία. '
    5: '«Θα έρθεις σήμερα;» τον ρώτησε. '
    6: 'Εκείνος δίστασε... Ήταν κουρασμένος, αλλά δεν ήθελε να ακυρώσει.\n\n'
    7: 'Στις 10:15 π.'
    8: 'μ. '
    9: 'συναντήθηκαν στο κέντρο της πόλης. '
    10: 'Ο κ. '
    11: 'Παπαδόπουλος τους χαιρέτησε και είπε: «Μην αργήσετε στη συνάντηση των 11:00». '
    12: 'Όλοι γέλασαν. '
    13: 'Γιατί; Κανείς δεν ήξερε ακριβώς!\n\n'
    14: 'Η θερμοκρασία ήταν 32,5 βαθμοί Κελσίου. '
    15: "Παρ' όλα αυτά, η Ελένη αποφάσισε να περπατήσει περίπου 2,5 χλμ. "
    16: 'μέχρι το μουσείο. '
    17: '«Καλή ιδέα;» αναρωτήθηκε. '
    18: 'Ίσως. '
    19: 'Ίσως όχι.\n\n'
    20: 'Το βράδυ κατέγραψε στο ημερολόγιό της: «Σήμερα ήταν παράξενη μέρα. Κουραστική. Όμορφη. Αξέχαστη.» Και μετά αποκοιμήθηκε.'

  sentencex [el]:
    1: 'Ο Νίκος ξύπνησε στις 7:30 π.μ. και κοίταξε το κινητό του. '
    2: 'Είχε τρία αναπάντητα μηνύματα από τη Μαρία. '
    3: '«Θα έρθεις σήμερα;» '
    4: 'τον ρώτησε. '
    5: 'Εκείνος δίστασε... '
    6: 'Ήταν κουρασμένος, αλλά δεν ήθελε να ακυρώσει.'
    7: '\n\n'
    8: 'Στις 10:15 π.μ. συναντήθηκαν στο κέντρο της πόλης. '
    9: 'Ο κ. Παπαδόπουλος τους χαιρέτησε και είπε: «Μην αργήσετε στη συνάντηση των 11:00». '
    10: 'Όλοι γέλασαν. '
    11: 'Γιατί; '
    12: 'Κανείς δεν ήξερε ακριβώς!'
    13: '\n\n'
    14: 'Η θερμοκρασία ήταν 32,5 βαθμοί Κελσίου. '
    15: "Παρ' όλα αυτά, η Ελένη αποφάσισε να περπατήσει περίπου 2,5 χλμ. "
    16: 'μέχρι το μουσείο. '
    17: '«Καλή ιδέα;» '
    18: 'αναρωτήθηκε. '
    19: 'Ίσως. '
    20: 'Ίσως όχι.'
    21: '\n\n'
    22: 'Το βράδυ κατέγραψε στο ημερολόγιό της: «Σήμερα ήταν παράξενη μέρα. Κουραστική. Όμορφη. Αξέχαστη.» '
    23: 'Και μετά αποκοιμήθηκε.'

  nupunkt [el]:
    1: 'Ο Νίκος ξύπνησε στις 7:30 π.μ.'
    2: 'και κοίταξε το κινητό του.'
    3: 'Είχε τρία αναπάντητα μηνύματα από τη Μαρία.'
    4: '«Θα έρθεις σήμερα;» τον ρώτησε.'
    5: 'Εκείνος δίστασε...'
    6: 'Ήταν κουρασμένος, αλλά δεν ήθελε να ακυρώσει.'
    7: 'Στις 10:15 π.μ.'
    8: 'συναντήθηκαν στο κέντρο της πόλης.'
    9: 'Ο κ. Παπαδόπουλος τους χαιρέτησε και είπε: «Μην αργήσετε στη συνάντηση των 11:00».'
    10: 'Όλοι γέλασαν.'
    11: 'Γιατί; Κανείς δεν ήξερε ακριβώς!'
    12: 'Η θερμοκρασία ήταν 32,5 βαθμοί Κελσίου.'
    13: "Παρ' όλα αυτά, η Ελένη αποφάσισε να περπατήσει περίπου 2,5 χλμ."
    14: 'μέχρι το μουσείο.'
    15: '«Καλή ιδέα;» αναρωτήθηκε.'
    16: 'Ίσως.'
    17: 'Ίσως όχι.'
    18: 'Το βράδυ κατέγραψε στο ημερολόγιό της: «Σήμερα ήταν παράξενη μέρα.'
    19: 'Κουραστική.'
    20: 'Όμορφη.'
    21: 'Αξέχαστη.»'
    22: 'Και μετά αποκοιμήθηκε.'

  spacy-sentencizer [el]:
    1: 'Ο Νίκος ξύπνησε στις 7:30 π.μ.'
    2: 'και κοίταξε το κινητό του.'
    3: 'Είχε τρία αναπάντητα μηνύματα από τη Μαρία. «'
    4: 'Θα έρθεις σήμερα;» τον ρώτησε.'
    5: 'Εκείνος δίστασε... Ήταν κουρασμένος, αλλά δεν ήθελε να ακυρώσει.'
    6: '\n\nΣτις 10:15 π.μ.'
    7: 'συναντήθηκαν στο κέντρο της πόλης.'
    8: 'Ο κ.'
    9: 'Παπαδόπουλος τους χαιρέτησε και είπε: «Μην αργήσετε στη συνάντηση των 11:00».'
    10: 'Όλοι γέλασαν.'
    11: 'Γιατί; Κανείς δεν ήξερε ακριβώς!'
    12: '\n\nΗ θερμοκρασία ήταν 32,5 βαθμοί Κελσίου.'
    13: "Παρ' όλα αυτά, η Ελένη αποφάσισε να περπατήσει περίπου 2,5 χλμ."
    14: 'μέχρι το μουσείο. «'
    15: 'Καλή ιδέα;» αναρωτήθηκε.'
    16: 'Ίσως.'
    17: 'Ίσως όχι.'
    18: '\n\nΤο βράδυ κατέγραψε στο ημερολόγιό της: «Σήμερα ήταν παράξενη μέρα.'
    19: 'Κουραστική.'
    20: 'Όμορφη.'
    21: 'Αξέχαστη.»'
    22: 'Και μετά αποκοιμήθηκε.'
```
</details>

| Rank | Library | N sents | Warm Time (ms) | The Verdict |
| --- | --- | --- | --- | --- |
| **1** | **yasbd** | **17** | 2.11 | **Cleanest output.** Preserves `π.μ.`, `κ.`, `χλμ.`, ellipses, decimal commas, and `«...»` quotes. |
| **2** | **blingfire** | 20 | 0.10 | **Very fast and keeps `π.μ.`/`χλμ.` intact**, but splits after `κ.` and breaks `«...»` quotes from following verbs. |
| **3** | **pysbd** | 20 | 3.22 | **Splits `π.`/`μ.` and after `κ.`**, though `«...»` quotes stay intact. |
| **4** | **sentsplit** | 20 | 11.88 | **Slowest here**; keeps `π.μ.`/`κ.`/`χλμ.`, but splits `«...»` quotes from following verbs and emits blank items. |
| **5** | **nupunkt** | 22 | 0.19 | **Splits `π.`/`μ.` and after `χλμ.`**, and splits inside the final `«...»` quote. |
| **6** | **spacy-sentencizer** | 22 | 0.50 | **Splits `π.`/`μ.`, after `κ.`, and `«...»` quotes** from following verbs. |
| **7** | **sentencex** | 23 | 0.07 | **Fastest, but splits after `χλμ.`** and detaches `«...»` quotes from following verbs (plus blank items). |
| **8** | **sentence-splitter** | 23 | 1.98 | **Splits after `κ.`** and detaches `«...»` quotes from following verbs (plus blank items). |


---

### Haitian Creole

Haitian Creole (Kreyòl) uses French-derived abbreviations (`fig.`, `p.`, `St.`, `p.m.`) and standard Latin punctuation. All 8 libraries now support `ht`.

```txt
Alo mond. Koman ou ye? Mwen byen. Kisa ou ap fè? Mwen ap li yon liv.
Gade fig. 2 pou rezilta yo. Li nan p. 55 nan liv la. Li empòtan.
Li te fèt nan mwa janv. Li te vini an fevriye. St. Michel se yon kote bèl.
Li toupre vil la. Li te di (Mwen prale demen.) pandan l ap pale.
Li te mande: Èske ou vini? Mwen repon wi. "Sa a se bèl." li di.
M pa konnen ki sa l ap pale de. Kilè l ap sispann?
Pwojè a te prèske fini... men nou jwenn yon pwoblèm. Jan te rele byen fò.
Mwen renmen Python. It is useful for data science.
The meeting is at 2 p.m. Mwen pral vini.
```

<details>
<summary>click to see output</summary>

```txt
  yasbd [ht]:
    1: 'Alo mond.'
    2: 'Koman ou ye?'
    3: 'Mwen byen.'
    4: 'Kisa ou ap fè?'
    5: 'Mwen ap li yon liv.'
    6: 'Gade fig. 2 pou rezilta yo.'
    7: 'Li nan p. 55 nan liv la.'
    8: 'Li empòtan.'
    9: 'Li te fèt nan mwa janv.'
    10: 'Li te vini an fevriye.'
    11: 'St. Michel se yon kote bèl.'
    12: 'Li toupre vil la.'
    13: 'Li te di (Mwen prale demen.) pandan l ap pale.'
    14: 'Li te mande: Èske ou vini?'
    15: 'Mwen repon wi.'
    16: '"Sa a se bèl." li di.'
    17: 'M pa konnen ki sa l ap pale de.'
    18: 'Kilè l ap sispann?'
    19: 'Pwojè a te prèske fini... men nou jwenn yon pwoblèm.'
    20: 'Jan te rele byen fò.'
    21: 'Mwen renmen Python.'
    22: 'It is useful for data science.'
    23: 'The meeting is at 2 p.m.'
    24: 'Mwen pral vini.'

  sentencex [ht]:
    1: 'Alo mond. '
    2: 'Koman ou ye? '
    3: 'Mwen byen. '
    4: 'Kisa ou ap fè? '
    5: 'Mwen ap li yon liv.\n'
    6: 'Gade fig. 2 pou rezilta yo. '
    7: 'Li nan p. 55 nan liv la. '
    8: 'Li empòtan.\n'
    9: 'Li te fèt nan mwa janv. '
    10: 'Li te vini an fevriye. '
    11: 'St. Michel se yon kote bèl.\n'
    12: 'Li toupre vil la. '
    13: 'Li te di (Mwen prale demen.) pandan l ap pale.\n'
    14: 'Li te mande: Èske ou vini? '
    15: 'Mwen repon wi. '
    16: '"Sa a se bèl." li di.\n'
    17: 'M pa konnen ki sa l ap pale de. '
    18: 'Kilè l ap sispann?\n'
    19: 'Pwojè a te prèske fini... men nou jwenn yon pwoblèm. '
    20: 'Jan te rele byen fò.\n'
    21: 'Mwen renmen Python. '
    22: 'It is useful for data science.\n'
    23: 'The meeting is at 2 p.m. Mwen pral vini.'

  pysbd [ht]:
    1: 'Alo mond. '
    2: 'Koman ou ye? '
    3: 'Mwen byen. '
    4: 'Kisa ou ap fè? '
    5: 'Mwen ap li yon liv.\n'
    6: 'Gade fig. 2 pou rezilta yo. '
    7: 'Li nan p. 55 nan liv la. '
    8: 'Li empòtan.\n'
    9: 'Li te fèt nan mwa janv. '
    10: 'Li te vini an fevriye. '
    11: 'St. Michel se yon kote bèl.\n'
    12: 'Li toupre vil la. '
    13: 'Li te di (Mwen prale demen.) pandan l ap pale.\n'
    14: 'Li te mande: Èske ou vini? '
    15: 'Mwen repon wi. '
    16: '"Sa a se bèl." li di.\n'
    17: 'M pa konnen ki sa l ap pale de. '
    18: 'Kilè l ap sispann?\n'
    19: 'Pwojè a te prèske fini... men nou jwenn yon pwoblèm. '
    20: 'Jan te rele byen fò.\n'
    21: 'Mwen renmen Python. '
    22: 'It is useful for data science.\n'
    23: 'The meeting is at 2 p.m. '
    24: 'Mwen pral vini.'

  sentsplit [ht]:
    1: 'Alo mond.'
    2: ' Koman ou ye?'
    3: ' Mwen byen.'
    4: ' Kisa ou ap fè?'
    5: ' Mwen ap li yon liv.\n'
    6: 'Gade fig.'
    7: ' 2 pou rezilta yo.'
    8: ' Li nan p. 55 nan liv la.'
    9: ' Li empòtan.\n'
    10: 'Li te fèt nan mwa janv.'
    11: ' Li te vini an fevriye.'
    12: ' St. Michel se yon kote bèl.\n'
    13: 'Li toupre vil la.'
    14: ' Li te di (Mwen prale demen.) pandan l ap pale.\n'
    15: 'Li te mande: Èske ou vini?'
    16: ' Mwen repon wi.'
    17: ' "Sa a se bèl." li di.\n'
    18: 'M pa konnen ki sa l ap pale de.'
    19: ' Kilè l ap sispann?\n'
    20: 'Pwojè a te prèske fini... men nou jwenn yon pwoblèm.'
    21: ' Jan te rele byen fò.\n'
    22: 'Mwen renmen Python.'
    23: ' It is useful for data science.\n'
    24: 'The meeting is at 2 p.m.'
    25: ' Mwen pral vini.'

  sentence-splitter [ht]:
    1: 'Alo mond.'
    2: 'Koman ou ye?'
    3: 'Mwen byen.'
    4: 'Kisa ou ap fè?'
    5: 'Mwen ap li yon liv.'
    6: 'Gade fig. 2 pou rezilta yo.'
    7: 'Li nan p.'
    8: '55 nan liv la.'
    9: 'Li empòtan.'
    10: 'Li te fèt nan mwa janv.'
    11: 'Li te vini an fevriye.'
    12: 'St. Michel se yon kote bèl.'
    13: 'Li toupre vil la.'
    14: 'Li te di (Mwen prale demen.) pandan l ap pale.'
    15: 'Li te mande: Èske ou vini?'
    16: 'Mwen repon wi.'
    17: '"Sa a se bèl." li di.'
    18: 'M pa konnen ki sa l ap pale de.'
    19: 'Kilè l ap sispann?'
    20: 'Pwojè a te prèske fini... men nou jwenn yon pwoblèm.'
    21: 'Jan te rele byen fò.'
    22: 'Mwen renmen Python.'
    23: 'It is useful for data science.'
    24: 'The meeting is at 2 p.m.'
    25: 'Mwen pral vini.'

  spacy-sentencizer [ht]:
    1: 'Alo mond.'
    2: 'Koman ou ye?'
    3: 'Mwen byen.'
    4: 'Kisa ou ap fè?'
    5: 'Mwen ap li yon liv.'
    6: '\nGade fig.'
    7: '2 pou rezilta yo.'
    8: 'Li nan p. 55 nan liv la.'
    9: 'Li empòtan.'
    10: '\nLi te fèt nan mwa janv.'
    11: 'Li te vini an fevriye.'
    12: 'St. Michel se yon kote bèl.'
    13: '\nLi toupre vil la.'
    14: 'Li te di (Mwen prale demen.)'
    15: 'pandan l ap pale.'
    16: '\nLi te mande: Èske ou vini?'
    17: 'Mwen repon wi. "'
    18: 'Sa a se bèl."'
    19: 'li di.'
    20: '\nM pa konnen ki sa l ap pale de.'
    21: 'Kilè l ap sispann?'
    22: '\nPwojè a te prèske fini... men nou jwenn yon pwoblèm.'
    23: 'Jan te rele byen fò.'
    24: '\nMwen renmen Python.'
    25: 'It is useful for data science.'
    26: '\nThe meeting is at 2 p.m. Mwen pral vini.'

  nupunkt [ht]:
    1: 'Alo mond.'
    2: 'Koman ou ye?'
    3: 'Mwen byen.'
    4: 'Kisa ou ap fè?'
    5: 'Mwen ap li yon liv.'
    6: 'Gade fig. 2 pou rezilta yo.'
    7: 'Li nan p. 55 nan liv la. Li empòtan.'
    8: 'Li te fèt nan mwa janv.'
    9: 'Li te vini an fevriye.'
    10: 'St. Michel se yon kote bèl.'
    11: 'Li toupre vil la. Li te di (Mwen prale demen.) pandan l ap pale.'
    12: 'Li te mande: Èske ou vini?'
    13: 'Mwen repon wi.'
    14: '"Sa a se bèl." li di.'
    15: 'M pa konnen ki sa l ap pale de.'
    16: 'Kilè l ap sispann?'
    17: 'Pwojè a te prèske fini... men nou jwenn yon pwoblèm.'
    18: 'Jan te rele byen fò.'
    19: 'Mwen renmen Python.'
    20: 'It is useful for data science.'
    21: 'The meeting is at 2 p.m. Mwen pral vini.'

  blingfire [ht]:
    1: 'Alo mond.'
    2: 'Koman ou ye?'
    3: 'Mwen byen.'
    4: 'Kisa ou ap fè?'
    5: 'Mwen ap li yon liv.'
    6: 'Gade fig. 2 pou rezilta yo.'
    7: 'Li nan p. 55 nan liv la.'
    8: 'Li empòtan.'
    9: 'Li te fèt nan mwa janv.'
    10: 'Li te vini an fevriye.'
    11: 'St.'
    12: 'Michel se yon kote bèl.'
    13: 'Li toupre vil la.'
    14: 'Li te di (Mwen prale demen.) pandan l ap pale.'
    15: 'Li te mande: Èske ou vini?'
    16: 'Mwen repon wi.'
    17: '"Sa a se bèl."'
    18: 'li di.'
    19: 'M pa konnen ki sa l ap pale de.'
    20: 'Kilè l ap sispann?'
    21: 'Pwojè a te prèske fini... men nou jwenn yon pwoblèm.'
    22: 'Jan te rele byen fò.'
    23: 'Mwen renmen Python.'
    24: 'It is useful for data science.'
    25: 'The meeting is at 2 p.m. Mwen pral vini.'
```
</details>

| Rank | Library | N sents | Warm Time (ms) | The Verdict |
| --- | --- | --- | --- | --- |
| **1** | **yasbd** | **24** | 1.80 | **Cleanest output.** Preserves `fig.`, `p.`, `St.`, `p.m.`, parentheticals, ellipses, and quotes cleanly. |
| **2** | **pysbd** | 24 | 4.13 | **Matches `yasbd`'s 24 sentences**, but leaves trailing `\n`s on several items. |
| **3** | **nupunkt** | 21 | 0.19 | **Under-splits some boundaries**, merging `p. 55` with `Li empòtan.`, the parenthetical, and `2 p.m.` with `Mwen pral vini.`. |
| **4** | **sentsplit** | 25 | 7.45 | **Slowest here**; splits `fig.` from `2` and adds leading spaces on most sentences. |
| **5** | **blingfire** | 25 | 0.08 | **Splits `St.` from `Michel`** and detaches `"Sa a se bèl."` from `li di.`. |
| **6** | **sentence-splitter** | 25 | 2.46 | **Splits `p.` from `55`**, while keeping the rest of the text clean. |
| **7** | **spacy-sentencizer** | 26 | 2.42 | **Over-splits `fig.`, `p.`, parentheticals, quotes, and `p.m.`** |
| **8** | **sentencex** | 23 | 0.03 | **Fastest, but splits `St.` from `Michel`**, merges `2 p.m.` with `Mwen pral vini.`, and leaves trailing `\n`s. |

## Conclusion

### The accuracy leader: yasbd

**yasbd** ranks #1 across every accuracy test in this suite—chat logs, compound abbreviations, CJK quotes, newline wrapping, emoji boundaries, and accented/low-resource inputs. Pure Python with no native dependencies, warm latencies in the ~0.3–5.2 ms range on these snippets (and ~351 ms / ~1,539 ms on full books) give it the cleanest overall boundary accuracy.

### Fast and selective: blingfire

**blingfire** runs in ~0.06–0.18 ms warm on these snippets and matches `yasbd` on French compound abbreviations, but its FSM approach is uneven elsewhere: it collapses the entire chat log into 1 sentence, splits Japanese quotes, and drops/splits abbreviations in Spanish, Polish, and Haitian Creole.

### Fastest but noisy: sentencex & sentence-splitter

**sentencex** is the fastest library on short snippets (~0.01–0.08 ms warm), but frequently leaves trailing `\n`/whitespace, emits blank fragments in complex academic/Greek text, and over-splits abbreviations in French, Polish, Spanish, and Haitian Creole.

**sentence-splitter** sits in the middle tier. It matches `yasbd` on French, struggles with abbreviations/newlines in other Latin-script tests, does not split CJK `。`/`？` in Japanese, and was archived in 2025.

### Fast warm speed, mixed edge cases: nupunkt

**nupunkt** posts very low warm times (~0.02–0.38 ms on snippets; 8.4 ms on *Alice in Wonderland* and 44.6 ms on *Sherlock Holmes*), matching `yasbd` on newline continuation and handling abbreviations well in English chat logs, but it splits inside Spanish/Greek quotes, merges some Haitian Creole boundaries, and does not segment `。`/`？` in Japanese.

### Slower and uneven: pysbd & sentsplit

**pysbd** is the slowest library on the book benchmarks (1,381.0 ms warm on *Alice*, 15,155.3 ms warm on *Sherlock*) and over-splits compound abbreviations in French, Polish, Spanish, and Greek as well as breaking on `\n` in newline-continuation text.

**sentsplit** is often the slowest on short snippets (~5.7–22.2 ms warm) and shows mixed behavior—keeping French compound abbreviations intact, but splitting on `\n`, leaving leading spaces, or failing to segment CJK `。`/`？` in Japanese.

### Heavy over-splitting: spacy-sentencizer

**spacy-sentencizer** lacks abbreviation disambiguation and quote-aware boundary rules, frequently splitting after abbreviations (`Fig.`, `Sec.`, `Eq.`, `Dr.`, `godz.`, `prof.`, `inż.`, `ul.`, `p. ej.`, `π.μ.`, `p.m.`), detaching quotes from attribution verbs, and leaving leading `\n`s. A `blank()` + `sentencizer` pipeline is a lightweight rule detector rather than a full boundary disambiguator.

### Pick one

**yasbd** when boundary accuracy and clean formatting matter across complex punctuation, chat text, or multiple languages—with warm runtimes suited to most pipelines and pure-Python portability.

**sentencex** or **nupunkt** when raw throughput is the priority and you can tolerate noisier boundaries or edge-case splits.
