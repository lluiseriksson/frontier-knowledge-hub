# Encoding Call-by-Push-Value in the pi-Calculus: Constructive Lean 4 ALL 3/3 Zero-Axiom [] Universal Multi-Step Operational Simulation, Star Transitivity & Divergence Preservation

- **Original Paper:** Benjamin Bennetzen, Nikolaj Rossander Kristensen, Hans Huttel, Peter Buus Steffensen, [arXiv:2612.01821](https://arxiv.org/abs/2612.01821)
- **Date (UTC):** 2026-12-03T17:02:08Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3845683668443977`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**)
- **Files:** [`src/verify_cbpv_pi_encoding.py`](src/verify_cbpv_pi_encoding.py), [`lean/CbpvPiEncoding.lean`](lean/CbpvPiEncoding.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Benjamin Bennetzen, Nikolaj Rossander Kristensen, Hans Huttel, Peter Buus Steffensen ([arXiv:2612.01821](https://arxiv.org/abs/2612.01821), *Encoding Call-by-Push-Value in the pi-Calculus*) encode reduced call-by-push-value lambda-calculus into internal pi-calculus and prove Gorla operational correspondence and divergence reflection.

## Our Verified Contribution

1. **ALL 3/3 Zero-Axiom [] Universal Multi-Step Operational Simulation, Star Transitivity & Divergence Preservation (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact 5-Step CBPV-to-pi Simulation Chain Audit (Python `0/0/0`, `3845683668443977`):** exact-Q/integer verification.
