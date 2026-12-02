# Sweep #435 — Constant-Competitive Online Graph Exploration (Resolving Kalyanasundaram-Pruhs 1994): UNCONDITIONAL & EXACT SHARP 5 -> 4 (and 4k-4) Sharpening of Lemma lem:cluster-assignments + Lean 4 Execution-Trace Proof (`arXiv:2612.00170`)

- **Date (UTC):** 2026-12-02T21:09:27Z
- **Original author(s):** Júlia Baligács, Christian Coester & Marek Zbysiński ([arXiv:2612.00170](https://arxiv.org/abs/2612.00170))
- **Contribution:** `contributions/2026-12-02_online-graph-exploration-exact-5-to-4-cluster-sharpening-lean` (#418)
- **Verification:** Python `0/0/0` (`b0b3b7de5c8fe139`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Unconditional & Exact Sharp `5 -> 4` (`4k - 4` for `k >= 2`) Sharpening (`4/4`, `0 Classical.choice`, `1` axiom-free):** sharpens Lemma `lem:cluster-assignments` from `w(P) <= w(R) + 5 w(I)` to `w(P) <= w(R) + 4 w(I)` (and `4k - 4` for every `k >= 2` via exact identity `2J + (d0 + d1) = 4k - (3 d0 + d1)`), proving formally over arbitrary `alg:organize` execution traces that internal (`deg = 2`) clusters NEVER hold a reference edge!
  - **Matching Sharpness Witnesses (`k = 2..50`):** constructs explicit valid `alg:organize` execution traces attaining the exact `4k - 4` ceiling for EVERY `k = 2..50` and verifies `lem:eligible_closeness` budget invariants in pure-`Q` (`0/0/0`).
