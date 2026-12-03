# Sweep #620 — Distance Matrix Inertia of Threshold Graphs: Constructive Lean 4 Exact Integer Sturm Principal-Minor Recurrence, h=1 PD Criterion & All-h Sharp Upper-Bound Family (`arXiv:2612.02794`)

- **Date (UTC):** 2026-12-03T03:40:22Z
- **Original author(s):** Dionatan R. Schmidt & Fernando C. Tura ([arXiv:2612.02794](https://arxiv.org/abs/2612.02794))
- **Contribution:** `contributions/2026-12-03_threshold-graph-distance-inertia-sturm-tridiagonal-pd-lean` (#604)
- **Verification:** Python `0/0/0` (`879492f0543e1aad`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Exact Integer Sturm Minors & All-`h` Sharp `n_+(D) = h + 1` Family (Lean 4 `3/3`, `0 Classical.choice`):** proves `h=1` PD criterion, Sturm 3-term strict growth, and universal all-`h` positive definiteness whenever `d_k >= 3`.
  - **Exact Rational Distance-Matrix Congruence Audit (`0/0/0`):** verifies exact Sylvester inertia on 8 threshold graphs (`h = 1..3`) matching `T > 0` iff `n_+(D) == h + 1`.
