# Sweep #694 — Monotone Boolean Functions with Antichain Boundary (ABM Functions): All-Zero-Axiom [] Lean 4 Poset Characterization, Disjoint Ideal-Filter Splits & Exact n = 1..4 ABM Counts (`arXiv:2612.03877`)

- **Date (UTC):** 2026-12-03T05:43:58Z
- **Original author(s):** Endre Boros, Peter L. Erdos & Gyorgy Turan ([arXiv:2612.03877](https://arxiv.org/abs/2612.03877))
- **Contribution:** `contributions/2026-12-03_abm-antichain-boundary-all-zero-axiom-poset-splits-lean` (#676)
- **Verification:** Python `0/0/0` (`f63e045535179c9e`), Lean 4.36.0 `3/3` (**ALL 3 axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **ALL-ZERO-AXIOM `[]` Universal Poset ABM Equivalence & Split Disjointness (Lean 4 `3/3`, ALL 3 axiom-free `[]`, `0 Classical.choice`):** proves `B(f)` antichain iff `forall y in maxF, x in minT, not (y <= x)` and `(down A_0) cap (up A_1) = empty` on arbitrary posets.
  - **Exhaustive `n = 1..4` Dedekind & ABM Enumeration (`0/0/0`):** verifies `D(1..4) = [3, 6, 20, 168]` and exact ABM counts `[2, 4, 11, 72]`.
