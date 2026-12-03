# Sweep #488 — Transposed Poisson Algebras: 4 Zero-Axiom Universal Identities (eq:cyc, fourvar, eq:pairs, keyid) & Constructive 2^s-1 Lie-Solvability Sharpness in Lean 4 (`arXiv:2612.02315`)

- **Date (UTC):** 2026-12-03T00:04:30Z
- **Original author(s):** Farukh Mashurov ([arXiv:2612.02315](https://arxiv.org/abs/2612.02315))
- **Contribution:** `contributions/2026-12-02_transposed-poisson-identities-and-lie-solvability-sharpness-lean` (#471)
- **Verification:** Python `0/0/0` (`a77aff01f819bcc4`), Lean 4.36.0 `8/8` (`0 Classical.choice`, `4` axiom-free)
- **Key verified results:**
  - **4 Zero-Axiom (`[]`) Universal Equational Identities + Constructive `2^s-1` Sharpness (Lean 4 `8/8`, `0 Classical.choice`, `4` axiom-free):** proves `eq:cyc`, `Lemma fourvar`, `eq:pairs`, and `Lemma keyid` with `[]` axioms, plus proves TP/Jacobi and `derivedExp k = 2^k - 1` sharpness on `Example sharp` for all `s >= 2`.
  - **Exact `Q[x,y]` Identity, Derived-Series (`s=2..6`) & `P_3(TP)` Rank Audit (`0/0/0`):** audits `432` quadruples, `N = 3,7,15,31,63` commutator ideals, and `dim P_3(TP) = 6`.
