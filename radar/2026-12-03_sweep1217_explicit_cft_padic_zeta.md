# Frontier Radar — Sweep #1217: Explicit Class Field Theory for Totally Real Fields via $p$-adic $\zeta$-Functions (`arXiv:2612.00415`)

- **Date:** 2026-12-03
- **Paper:** Martí Roset (ETH Zürich) & Peter Xu (UCLA), *Explicit class field theory for totally real fields via $p$-adic $\zeta$-functions* ([arXiv:2612.00415](https://arxiv.org/abs/2612.00415), `math.NT`)
- **Contribution:** `#1175` — [`contributions/2026-12-03_explicit_cft_padic_zeta/NOTE.md`](../contributions/2026-12-03_explicit_cft_padic_zeta/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1240` | **Ledger ID:** `LEM-2026-12-03-14813`
- **Running Total:** **3,500 / 3,500 MILESTONE** verified Lean 4.36.0 theorems (`0 sorry`, `0 Classical.choice`).

## Key Verified Deliverables

1. **Three-Admissible-Character Decomposition & Concrete CRT Witnesses (`Prop. 2.8`, `Lem. 2.6/2.7`, `T1`–`T7`, `T11`):** Axiom-free (`[]`) proofs of $\psi\nu\eta = \chi$, admissibility parity, compositum kernel inclusion, and $(p-1)$-th power torsion elimination; explicit pure-integer CRT witnesses on $\mathbb{Q}(\sqrt{5})$ ($q=11$, $p=19,29,31$) and cyclic totally real cubic $\mathbb{Q}(\zeta_7+\zeta_7^{-1})$ (Sturm sign brackets + split $p=13$ Lagrange-CRT).
2. **Single-Prime Generator Descent (`Lem. 2.12`, `Prop. 2.13`, `T8`–`T10`):** Formalized $\beta = \sqrt{a}(w - w^{-1})$ Galois invariance, exact linear equivalence $\beta^2 = a(s - 2)$ ($s = w^2 + w^{-2}$), $(w^2)^2 - s w^2 + 1 = 0$, and $c(\beta) = -\beta \ne \beta$.
3. **Inert-Prime $\mathbb{Q}_p$-Rationality (`Sec. 3`: `Lem. 3.1`, `Thm. 3.2`, `Cor. 3.3`, `Thm. 3.4`, `T13`–`T16`):** Axiom-free (`[]`) general-group proofs of valuation equivariance and local rationality $\tau(\sigma u) = \sigma u$ (audited on $D_4, D_6, D_8, D_{10}$), plus norm-degree logarithm factor $\log_p(x^d) = d\log_p(x)$.
4. **Stickelberger $T$-Smoothing & Brumer–Stark-Free Virtual Units (`Prop. A.2`, `T12`, `T17`–`T20`):** Verified exact $L(\chi_D, 0)$ across 10 fundamental discriminants, $T$-smoothing denominator cancellation ($2, 3$), minus-part identity $c\Theta = -\Theta$ (`[]`), and virtual-unit valuation $h\cdot\zeta_{R,T}(\sigma, 0)$.
5. **Verification:** Python `ALL PASS` (`11 ms`, SHA-256 `664a79a101832c1b28d67e69cbda521722126fa86376d3522a539dd7c7389062`) + Lean 4.36.0 `20/20` (`1.51 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`12` axiom-free `[]`**).
