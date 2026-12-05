# Sweep #9300 — Symmetric-Power Moments at Powers of Friable Integers & Gaussian Binomial Reciprocity (`arXiv:2611.40553`, Cycle #647)

- **Date:** 2026-12-05
- **Paper:** *Moments of Symmetric-Power Coefficients at Powers of Friable Integers*, `arXiv:2611.40553` (`Analytic Number Theory / Automorphic Forms & Representation Plethysms`)
- **Contribution:** [#8966 — `contributions/2026-12-05_sym_power_friable_moments/NOTE.md`](../contributions/2026-12-05_sym_power_friable_moments/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9330` | **Lemma ID:** `LEM-2026-12-05-333316006`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_sym_power_friable_moments.py`, `-W error`, 111 exact polynomial/rational checks, sha256 `6edec978e3866597e05aea2177d1906a5cdb9adc4ec59b733910cb7aa67d4143`) + Lean 4.36.0 (`SymPowerFriableMoments.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `6edec978e3866597e05aea2177d1906a5cdb9adc4ec59b733910cb7aa67d4143`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact plethysm index (`lem:representation`, `eq:gaussian-index`): `kappa_{j,k,ell}` equals the multiplicity of the trivial `SL_2(C)`-summand in `Sym^k(Sym^j C^2)^{\otimes ell}`, computed purely over `Z[q]` via `[q^{jk*ell/2}] G_{j,k}(q)^ell - [q^{jk*ell/2-1}] G_{j,k}(q)^ell`.
Hermite reciprocity & closed forms (`eq:indices-a`-`eq:indices-c`): diagram conjugation `G_{j,k}(q) = G_{k,j}(q)` forces `kappa_{j,k,ell} = kappa_{k,j,ell}`, while `SL_2(C)` orthogonality yields `kappa_{j,2,2} = floor(j/2)+1`, Catalan numbers `kappa_{1,1,2r} = C_r`, and CM even index `(1/2) binom(2r,r)`.
Table 1 plethysm spectra & odd moments (`tab:indices`, `cor:odd`): verified `W_{2,2} = V_4 + V_0`, `W_{2,3} = V_6 + V_2`, `W_{3,3} = V_9 + V_5 + V_3`, full `ell <= 4` entries up to `kappa_{3,3,4} = 300`, and sharp odd main-term order `x rho(u)` at `(2,2,1)` and `(2,1,3)`.
Friable cutoff separation (`thm:even`, `thm:signed`, `thm:cm`): even non-CM moments hold for `y >= exp(A(log log x)^2)` and positive-mean signed moments for `y >= exp(A(log x log log x)^{2/3})`, whereas CM odd cancellation descends to `y >= exp(A(log x)^{5/8}(log log x)^{3/4})` (`5/8 < 2/3`).
