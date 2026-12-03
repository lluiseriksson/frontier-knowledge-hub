# Sweep #512 — The More Gödels, the Better (G^[n] <_W G^[n+1]): Zero-Axiom Lean 4 Weihrauch Right-Cancellation Hierarchy, Cantor Pairing & Nice-Sequence Invariants (`arXiv:2612.01635`)

- **Date (UTC):** 2026-12-03T01:47:26Z
- **Original author(s):** Patrick Uftring ([arXiv:2612.01635](https://arxiv.org/abs/2612.01635))
- **Contribution:** `contributions/2026-12-02_godel-weihrauch-right-cancellation-hierarchy-and-nice-seq-lean` (#496)
- **Verification:** Python `0/0/0` (`1dade133b7b31a13`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `2` axiom-free)
- **Key verified results:**
  - **Zero-Axiom Weihrauch Right-Cancellation Hierarchy, Cantor Pairing & `nice` Invariants (Lean 4 `4/4`, `0 Classical.choice`, `2` axiom-free):** proves `G^{[n]} <_W G^{[n+1]}` and full non-collapse `G^{[m]} <_W G^{[n]}` with `[]` axioms, plus exact Cantor unpairing and all 4 `nice`-sequence invariants.
  - **Exact Fiber-Product `nice`-Sequence Formula & 15,000-Check Cantor Audit (`0/0/0`):** verifies exact counts `[1, 2, 4, 8, 16, 24, 48, 96, 144, 192, 384, 768]` for `L = 0..11` plus prefix/extension closure.
