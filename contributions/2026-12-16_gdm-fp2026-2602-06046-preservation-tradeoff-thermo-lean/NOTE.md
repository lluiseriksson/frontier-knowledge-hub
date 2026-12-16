# formal-papers-2026: The Preservation Tradeoff Thermodynamic Bound (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Brandes), [github:google-deepmind/formal-papers-2026/2602.06046](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06046)
- **Date (UTC):** 2026-12-16T04:29:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`31af7b51d857fded`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_preservation_tradeoff_thermo.py`](src/verify_gdm_preservation_tradeoff_thermo.py), [`lean/GdmPreservationTradeoffThermo.lean`](lean/GdmPreservationTradeoffThermo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.06046](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06046)) formalizes Brandes's thermodynamic preservation tradeoff bound in the diminishing-returns regime in Lean 4.

## Our Verified Contribution

1. **Universal Entropy-Preservation Budget Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Preservation Tradeoff Thermo Audit (Python `0/0/0`, `31af7b51d857fded`):** exact rational/integer audit.
