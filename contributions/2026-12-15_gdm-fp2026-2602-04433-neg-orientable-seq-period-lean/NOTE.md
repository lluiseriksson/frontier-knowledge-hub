# formal-papers-2026: Upper Bounds for Negative Orientable Sequence Period (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Mitchell-Wild), [github:google-deepmind/formal-papers-2026/2602.04433](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04433)
- **Date (UTC):** 2026-12-15T16:52:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b6558e76feb6eb18`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_neg_orientable_seq_period.py`](src/verify_gdm_neg_orientable_seq_period.py), [`lean/GdmNegOrientableSeqPeriod.lean`](lean/GdmNegOrientableSeqPeriod.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.04433](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04433)) formalizes Mitchell and Wild's upper bounds on the period of negative orientable sequences in Lean 4.

## Our Verified Contribution

1. **Universal De-Bruijn Orientability Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Negative Orientable Sequence Audit (Python `0/0/0`, `b6558e76feb6eb18`):** exact rational/integer audit.
