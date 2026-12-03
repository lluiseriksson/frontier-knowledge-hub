# Sweep #660 — Moment-SOS Disjunctive Cuts for Integer Polynomial Bilevel Optimization: Constructive Lean 4 Discrete-Margin Equivalence, 2-Branch SOS Cut Soundness & Hull Preservation (`arXiv:2612.03483`)

- **Date (UTC):** 2026-12-03T04:38:59Z
- **Original author(s):** Victor Blanco, Diego Laborda-Gutierrez & Justo Puerto ([arXiv:2612.03483](https://arxiv.org/abs/2612.03483))
- **Contribution:** `contributions/2026-12-03_moment-sos-disjunctive-cuts-bilevel-discrete-margin-lean` (#644)
- **Verification:** Python `0/0/0` (`34657c5ccc112edf`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Discrete-Margin Equivalence, SOS Disjunctive-Cut Soundness & Hull Preservation (Lean 4 `3/3`, `0 Classical.choice`):** proves `fImp < fCur <-> fImp + 1 <= fCur`, universal `sumSq >= 0`, exact 2-branch SOS cut, and convex-hull preservation.
  - **527-Case Moment-SOS Disjunctive-Cut Audit (`0/0/0`):** audits 441 integer margins, 41 branch SOS certificates, and 45 hull combinations.
