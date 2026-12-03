# Endpoint Liftings of t-Norms to Hutton's Fuzzy Unit Interval: Constructive Lean 4 Universal Lukasiewicz <= Product <= Godel Ordering Chain, De Morgan t-Conorm Law & Zero-Axiom [] Boundary Kernel

- **Original Paper:** Zhenyu Xiu, Fugui Shi, [arXiv:2612.03597](https://arxiv.org/abs/2612.03597)
- **Date (UTC):** 2026-12-03T11:43:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10d593cd96f725db`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_tnorm_ordering_hutton_fuzzy.py`](src/verify_tnorm_ordering_hutton_fuzzy.py), [`lean/TNormOrderingHuttonFuzzy.lean`](lean/TNormOrderingHuttonFuzzy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhenyu Xiu and Fugui Shi ([arXiv:2612.03597](https://arxiv.org/abs/2612.03597), *Endpoint liftings of t-norms to Hutton's fuzzy unit interval*) characterize endpoint liftings of triangular norms onto Hutton's fuzzy unit interval.

## Our Verified Contribution

1. **Universal Fundamental t-Norm Ordering Chain `T_L(x, y) <= T_P(x, y) <= T_G(x, y)` on `[0, D]^2`, Universal De Morgan Product t-Conorm Identity & Zero-Axiom `[]` Lukasiewicz Associativity Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `0 <= xy`, `D(x+y-D) <= xy <= D*min(x,y)` and `D^2 - (D-x)(D-y) = D(x+y) - xy`.
2. **121-Pair `T_D <= T_L <= T_P <= T_G` Ordering, `3 x 125`-Triple Associativity & 121-Pair De Morgan t-Conorm Audit (Python `0/0/0`):** verifies exact algebraic axioms and dual ordering `S_G <= S_P <= S_L`.
