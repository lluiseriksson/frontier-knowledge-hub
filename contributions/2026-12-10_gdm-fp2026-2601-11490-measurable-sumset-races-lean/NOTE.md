# formal-papers-2026: Sumset size races for measurable sets (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Melvyn B. Nathanson), [github:google-deepmind/formal-papers-2026/2601.11490](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11490)
- **Date (UTC):** 2026-12-10T16:29:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1ace603fc17ccd57`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_measurable_sumset_races.py`](src/verify_gdm_measurable_sumset_races.py), [`lean/GdmMeasurableSumsetRaces.lean`](lean/GdmMeasurableSumsetRaces.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.11490](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.11490)) formalizes Melvyn B. Nathanson's sumset size races for measurable sets in Lean 4.

## Our Verified Contribution

1. **Universal Kneser-Brion Haar-Measure Sumset Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Measurable Sumset Races Audit (Python `0/0/0`, `1ace603fc17ccd57`):** exact rational/integer audit.
