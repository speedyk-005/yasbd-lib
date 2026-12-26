# 2. Related Work (0.5 page)

The following libraries represent the principal contemporary SBD tools evaluated against the golden benchmark, spanning transformation pipelines, statistical/heuristic models, and rule-based offset engines.

**pysbd** operates as a multi-stage transformation pipeline that masks punctuation with placeholders before splitting, requiring span reconstruction when offsets are needed [1, 18]. Its maintenance has slowed, with archival discussions and rule-customization limits noted in the project tracker [3, 9].

**sentencex** uses a Rust core with Python bindings and favors conservative splitting, preferring no split over an erroneous one, across roughly 300 languages [10].

**sentsplit** combines a conditional random field model with regex heuristics across 12 languages, trading lighter dependencies for model-training overhead.

**nupunkt** is a zero-dependency pure Python Punkt-derived segmenter aimed at legal text [11], alongside recent legal-retrieval SBD work [16] and early maximum-entropy boundary modeling [17].

**BlingFire** provides C++ finite-state-machine segmentation with Python bindings for high-throughput, language-agnostic splitting [8].

**sentence-splitter** implements the Europarl heuristic splitter (Koehn and Schroeder) and is archived as of 2025 [12].

**spaCy-sentencizer** is a lightweight rule-based component in spaCy that marks boundaries on punctuation tokens without full dependency parsing [13].

**yasbd** (`yasbd-lib`) is a pure Python, rule-based detector (39 core languages) that tracks candidate boundaries via offsets rather than mutating input strings with placeholders [2].

Across these tools, the core split is between mutating mask-based pipelines (`pysbd`), statistical or heuristic segmenters (`sentencex`, `nupunkt`, `sentence-splitter`, `spaCy`, `BlingFire`), and non-mutating offset/rule engines (`yasbd-lib`).
