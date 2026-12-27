# 3. Method

![Two-pass architecture flowchart](../../assets/flowchart_two_pass_architecture.png)

**3.1 Two-pass offset engine.** Given an immutable input string $S$ of length $n$, `yasbd-lib` produces sentence boundaries as half-open character index pairs $(i, j)$ (or split views derived from them) without rewriting $S$. *Pass 1 (candidate scan)* records indices of potential terminators and structural delimiters in a single linear sweep, bounding long runs of repeated punctuation, whitespace, or brackets so pathological inputs do not stall. *Pass 2 (elimination & span emission)* evaluates each candidate against contextual windows (preceding token, trailing whitespace/case, and quote/bracket nesting depth) and drops false splits before emitting final boundaries.

**3.2 Abbreviation and lexical tables.** Rather than embedding disambiguation solely inside monolithic regexes, the engine organizes per-language rule sets into twelve categories defined in the repository's rule template [6, 19]: `TERMINATORS`, `TITLE_ABBRVS`, `DOTTED_GEOPOL_ABBRVS`, `CORP_ENTITY_ABBRVS`, `REFERENCE_ABBRVS`, `SECTION_MARKERS`, `INLINE_ONLY_ABBRVS`, `NAMES_WITH_EXCLAMATION`, `DATE_ABBRVS`, `COMMON_SENT_STARTERS`, `POST_QUOTATIVE_PARTICLES`, and `REPORTING_WORDS`. Language profiles extend shared base sets via set unions (`Rules.<SET> | {...}`) or declare standalone sets for unicase/weakly-cased scripts (`COMMON_SENT_STARTERS`, `POST_QUOTATIVE_PARTICLES`, `REPORTING_WORDS`). Lookup order resolves exact-match abbreviations before structural heuristics, while context checks guard against sentence-final abbreviations followed by capitalized starters.

**3.3 Edge-case rules.** Each rule targets a specific failure mode from the benchmark:
- **(a) Roman-numeral list markers:** Suppresses splits after tokens such as `II.`, `III.`, and `XII.` when they match list/outline positions rather than prose endings.
- **(b) CJK quote pairs:** Tracks paired CJK quotation marks so terminal punctuation inside closed quotes stays attached to the enclosing clause.
- **(c) Lowercase / mixed-case continuations:** Provides only partial handling of non-standard casing after internal boundaries rather than aggressively overriding or splitting every case.
- **(d) Emoji attachment:** Keeps trailing emoji clusters attached to the preceding sentence unless separated by explicit boundary markers.
- **(e) Newline continuations:** Distinguishes hard paragraph/line breaks from soft wraps inside lists or headings.
- **(f) Informal chat punctuation:** Bounds repeated `?`/`!` runs and ellipsis sequences without over-splitting.

**3.4 Extensibility, packs, and integration.** Core v1.x ships with 39 frozen built-in languages. External packs (`external_lang_packs`) extend locale coverage without mutating core tables (following the community rule schema [6]) under an explicit contract for precedence, fallback, and override conflict resolution. For domain or layout overrides outside prose defaults (such as UI callouts, domain-specific abbreviations, ...), callers can attach a post-processing hook that adjusts boundary indices in place while keeping $(i, j)$ offsets aligned with $S$; adapters expose those spans to downstream consumers without copying or re-tokenizing [2]. Full parameter catalogs, flags, and usage recipes remain in the repository documentation rather than the specification.
