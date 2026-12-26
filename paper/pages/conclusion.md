# 7. Conclusion

`yasbd-lib` v1.1.1 demonstrates that a pure-Python, two-pass offset engine can deliver state-of-the-art boundary accuracy across complex punctuation, informal chat logs, and multilingual stress cases without mutating input strings or relying on native C++/Rust runtimes. Across the 112-case English golden benchmark, it achieves 111/112 passed (99.1%), 100.0% precision, and 99.7% F1, outperforming `pysbd` (89/112, 91.1% F1) and all six other baselines, while ranking first across the ten curated domain and language stress suites and maintaining native character-span tracking.

On the 2,000-abstract GENIA biomedical corpus (16,484 sentences), it reaches 1834/2000 exact match (91.7%) and leads boundary-level F1 at 99.4% (99.7% precision, 99.0% recall), while `sentencex` leads strict exact match at 92.3% [4].

On full-book throughput, `yasbd-lib` reduces warm latency by roughly 10× relative to `pysbd` on *The Adventures of Sherlock Holmes* (1,538.9 ms vs. 15,155.3 ms) and remains competitive with `spaCy-sentencizer`, though compiled and statistical tools (`sentencex`, `blingfire`, `nupunkt`) still hold a clear speed advantage on raw batch runs. Freezing the core language set at 39 profiles while delegating additional locales to external packs (`yasbd-auxlang`, `yasbd-union`) and keeping optional dependencies lazy preserves API stability and a lightweight runtime footprint.

## 7.1 Future Work

* **Lowercase and discourse continuations:** Address the remaining recall gap on non-standard, lowercased sentence starters without introducing spurious splits on abbreviations or chat fragments.
* **Larger-scale evaluation:** Expand beyond major English-centric benchmarks (curated edge cases, GENIA biomedical abstracts, and two literary texts) to multilingual, multi-domain annotated treebanks with unified hardware profiles.
* **Pack and ecosystem validation:** Measure segmentation accuracy, conflict resolution, and overhead across external language packs and downstream pipeline integrations (`spaCy` v3+, `StreamCleaner`, and the `pysbd` adapter).
