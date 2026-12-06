# Sweep #13881 — Ye (arXiv:2611.31915): Simple Critical-Line Zeros of Zeta & Dirichlet L-Functions (`arXiv:2611.31915`, Cycle #1214)

- **Date:** 2026-12-06
- **Paper:** *Zeros of the Riemann zeta function on the critical line via Bombieri and Murty--Zaharescu*, `arXiv:2611.31915` (`math.NT`)
- **Contribution:** [#12968 — `contributions/2026-12-06_ye_riemann_zeta_montgomery_taylor_zeros/NOTE.md`](../contributions/2026-12-06_ye_riemann_zeta_montgomery_taylor_zeros/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13911` | **Lemma ID:** `LEM-2026-12-06-333316573`
- **Verification:** **CLEAN PASS** — verify_ye_riemann_zeta_montgomery_taylor_zeros.py PASS 52/52 + YeMontgomeryTaylorCriticalZeros.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `a230e99b65ef5737c791fc1d8069e2f5cf7822872e9011be062af6437fd114f2`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Canceled all sqrt(2) factors via u^2 = 1/2 alternating Taylor series to bracket 3/2 - (1/sqrt(2))*cot(1/sqrt(2)) cleanly inside (67250/100000, 67251/100000) > 2/3 with zero floats.
Verified Murty-Zaharescu / Montgomery pair-correlation weight integrals 1 + b^2/3 (tent) and 1 + b^2/2 (quadratic) plus Euler-factor critical-strip zero invariance.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving Taylor denominator expansions, Montgomery > 2/3 rational bounds, tent vs quadratic weight gaps, and strip Euler-factor non-vanishing.
