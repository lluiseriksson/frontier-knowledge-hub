# Sweep #4715 — Rational Hodge Splitting & Galois Uniqueness for a Hulek–Verrill Threefold (`arXiv:2612.04977`, Cycle #341)

- **Date:** 2026-12-04
- **Paper:** *Rational Hodge splitting and Galois uniqueness for a Hulek--Verrill threefold*, `arXiv:2612.04977` (`math.NT` / `math.AG`)
- **Contribution:** [#4613 — `contributions/2026-12-04_hulek_verrill_modularity/NOTE.md`](../contributions/2026-12-04_hulek_verrill_modularity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4740` | **Lemma ID:** `LEM-2026-12-04-333315701`
- **Verification:** **CLEAN PASS** — pure-stdlib exact modular/AESZ34/31-adic DP verifier `OVERALL: ALL PASS` (SHA-256 `5cd188a16efa75cff9749e7bbabed55ff9b72d2d266fbcc798160b53dedc0fee`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
1. **Dummigan's Conjecture 1.1 Level-14 Newform Basis & Hecke Spectrum (`sec:A6`, `comp:C7`):** Generated `f_2 = eta(z)eta(2z)eta(7z)eta(14z)` and `f_4` (`14.4.a.a`) from exact `E_2` Fourier series through `q^36`, confirmed rank-4 Sturm basis over `q^1..q^8`, verified `char(T_3) = (X-8)(X+2)^3` and Hecke eigenvalues `(8,-2,-7)` / `(-2,2,7)`.
2. **Two-Parameter Involution `Psi`, Unique Crossing `(7,1)`, & AESZ34 (`prop:C`, `comp:C1b`):** Proved exact algebraic transfer identities `u'=64/u`, `D_2'=16D_4/u^2`, `D_4'=256D_2/u^2`, unique crossing at `(7,1)` inside `S` (`(-9,1)` hits `D_2=0`), and exact differential equality `-m(m-1)^3 g [L_34|_{z=1/m}] g^-1 = L_Gamma`.
3. **`31`-Adic Laurent DP & Orbit Census (`comp:C8`, `comp:C9`):** Verified the `5`-stage DP `eq:Vd3` against `g^n`, reproduced the exact `131` orbits (`36,549` entries for `n<=278`), `187` pole-9 canonical basis vectors, and `201600 = 240 * lcm(1..8)` (`T1`–`T20`).
