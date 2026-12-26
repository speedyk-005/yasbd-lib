# 1. Introduction (1 page)

[Image: flowchart_two_pass_architecture.png]

**1.1 Problem statement.** Sentence boundary detection (SBD) is a foundational step in NLP pipelines. Abbreviations such as `Dr.` and `U.S.A.`, decimal numbers, URLs, nested quotes, ellipses, and informal punctuation make naive period splitting unreliable. Misplaced boundaries propagate into downstream tasks: information extraction, summarization, translation, and readability analysis.

**1.2 A brief history of SBD approaches.** Early SBD systems relied on handcrafted rules or maximum-entropy models, starting with Reynar and Ratnaparkhi (1997) [17], followed by unsupervised Punkt-style segmentation (Kiss and Strunk, 2006) and later neural or hybrid tools. In practice, libraries such as `pysbd` [1], `sentencex` [10], and `spaCy` [13] trade off coverage, speed, and span fidelity. Statistical models trained on general prose still struggle with legal citations, chat text, or low-resource languages without retraining.

**1.3 yasbd-lib's approach.** Rather than relying on learned weights or mutating input text with placeholder masks, `yasbd-lib` [2] pairs curated rule tables with a two-pass offset/pointer scan that collects candidate boundaries and filters false positives. The goal is deterministic segmentation and direct character-span alignment across 39 core languages.

**1.4 Paper organization.** Section 2 surveys contemporary SBD tools (eight baselines plus `yasbd-lib`). Section 3 details the two-pass offset architecture and rule categories. Section 4 presents the 112-case English edge-case suite and throughput measurements on *Alice* (1,447 sentences) and *Sherlock* (5,983 sentences). Section 5 analyzes per-category errors. Section 6 discusses maintenance, stability, and alignment trade-offs [4]. Section 7 concludes with limitations and future work.
