# Sweep #443 — Semilinear Symplectic Splitting Subspaces & Self-Adjoint Matrix Atoms: Constructive Lean 4 Proofs of Weyl Additivity (eq:longest), Even-H Count (thm:geometric) & Conjecture 7.3 (eq:zenodo-quartic) (`arXiv:2612.01576`)

- **Date (UTC):** 2026-12-02T21:09:28Z
- **Original author(s):** Tomoya Hayata & Takahiro Tsushima ([arXiv:2612.01576](https://arxiv.org/abs/2612.01576))
- **Contribution:** `contributions/2026-12-02_symplectic-splitting-subspaces-weyl-additivity-even-h-and-zenodo-quartic-lean` (#426)
- **Verification:** Python `0/0/0` (`837f3627d0374363`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Lean 4 Formalization (`4/4`, `0 Classical.choice`):** proves Type-`C_N` Weyl length additivity `r*ell + b = N^2` (**Lemma `eq:longest`**) AND exact exponent gap `ell = a + N` for all `s, r >= 1`, the even-`H` geometric-series closed form (**Theorem `thm:geometric`**), the quartic Conjecture 7.3 identity (**Corollary `cor:zenodo-conjectures`(i)**), and a kernel cert for `w^r * w_J = w_0` in `W(C_2), W(C_4), W(C_6)` plus even-`H` `F_4` (`#X_{1,1} = 5`).
  - **Direct Finite-Field & Type-`C_N` Enumeration:** verifies concrete signed-permutation lengths on `15` `(s, r)` pairs, directly enumerates `#X_{s,r}(T)` over `F_2` (`3, 5, 10`), `F_3` (`4, 10`), and semilinear `F_4` (`5`) matching `thm:geometric` 100%, and audits `81` fiber-integrality cases + `12` quartic Conjecture 7.3 instances (`0/0/0`).
