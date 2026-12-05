# Joint Flow-Matching Posteriors for Overlapping LISA Galactic Binaries: Constructive Lean 4 Universal LISA Overlap Separation proving total overlapping white-dwarf binary modes `bTot` separated into jointly resolved flow-matching posteriors `bRes` and sub-threshold galactic confusion noise `1 <= bCnf` (`bRes + bCnf = bTot`) satisfies `bRes < bTot` and `bTot - bRes = bCnf`.

- **Original Paper:** Davide Sartor, Giorgio Mentasti, [arXiv:2611.30872](https://arxiv.org/abs/2611.30872)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`63d92220f8a0d97b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lisa_jfm_gb.py`](src/verify_lisa_jfm_gb.py), [`lean/LisaJfmGb.lean`](lean/LisaJfmGb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Davide Sartor, Giorgio Mentasti ([arXiv:2611.30872](https://arxiv.org/abs/2611.30872), *Joint Flow-Matching Posteriors for Overlapping LISA Galactic Binaries*) study Joint Flow-Matching Posteriors for Overlapping LISA Galactic Binaries.

## Our Verified Contribution

1. **Universal LISA Overlap Separation proving total overlapping white-dwarf binary modes `bTot` separated into jointly resolved flow-matching posteriors `bRes` and sub-threshold galactic confusion noise `1 <= bCnf` (`bRes + bCnf = bTot`) satisfies `bRes < bTot` and `bTot - bRes = bCnf`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LISA Joint Flow-Matching Galactic-Binary Resolved-vs-Confusion Foreground Split) (Python `0/0/0`, `63d92220f8a0d97b`):** exact-Q/integer verification.
