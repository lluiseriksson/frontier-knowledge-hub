# Sweep #442 — Parity Counts for Exact Bit-by-Bit PDC Sampling of Contingency Tables: Complete Constructive Lean 4 Proofs of lem:box & thm:layercount + Executable Layer-DP & lem:inv Audit (`arXiv:2612.00437`)

- **Date (UTC):** 2026-12-02T21:09:28Z
- **Original author(s):** Stephen DeSalvo ([arXiv:2612.00437](https://arxiv.org/abs/2612.00437))
- **Contribution:** `contributions/2026-12-02_pdc-contingency-parity-counts-lem-box-layercount-and-mid-column-dp-lean` (#425)
- **Verification:** Python `0/0/0` (`d514058a4d0b37ec`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Complete Constructive Lean 4 Proofs (`4/4`, `0 Classical.choice`, `1` axiom-free):** proves the residual box invariant **Lemma `lem:box`** for all depths `ell`, BOTH cardinality bounds of **Theorem `thm:layercount`** (box width `< n` and same-parity count `<= n/2 + 1`), exact binary-layer bijection & margin decomposition for arbitrary rows, and a ZERO-AXIOM kernel cert for **Example `ex:2x2`** (`|T|=3, Sigma=1`).
  - **Executable Layer-DP & Mid-Column `lem:inv` Audit:** implements the full layer DP (`eq:layercount`), parity-restricted counts (`cor:parity`), and bit-by-bit conditional tables (`eq:n01sigma`, `lem:inv`), matching brute-force enumeration 100% on `ex_2x2` (`|T|=3`), `2x3` (`|T|=12`), `3x3` (`|T|=65`), and `2x2_large` (`|T|=11`) across `23` cell-level `lem:inv` checks (`0/0/0`).
