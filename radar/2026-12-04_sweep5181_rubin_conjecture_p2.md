# Sweep #5181 — Rubin's Conjecture at p=2 (Burungale-Kezuka) (`arXiv:2612.05177`, Cycle #370)

- **Date:** 2026-12-04
- **Paper:** *Rubin's conjecture at the prime 2*, `arXiv:2612.05177` (`math.NT`)
- **Contribution:** [#5035 — `contributions/2026-12-04_rubin_conjecture_p2/NOTE.md`](../contributions/2026-12-04_rubin_conjecture_p2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5206` | **Lemma ID:** `LEM-2026-12-04-333315730`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float exact Q(zeta_3), Q(zeta_3)[x]/(g(x)) & Q(sqrt(-11)) verifier OVERALL: ALL PASS (SHA-256 `481715219ab31c2220033cd4e1075f8eaaae915a5a6ab20bc4f3236f526f7076`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified 2-adic Lubin-Tate local unit quotients (O/2^m O)^times of order 3*2^{2m-2} (m=1..4), truncated 2-adic log Fr-eigenspace splitting ord_2(log(sqrt(-3)))=1 (lem:split), and ray/ring class degree matching (lem:levels, lem:locglob).
- Proved Lemma lem:eta ([3]P == (zeta_3^2*x, -y-1) => [eta]P=O) identically in exact coordinate quotient ring Q(zeta_3)[x,y]/(g(x), E(x,y)) on CM curve 27a1, plus lem:distrib factor beta^{-3} and prop:exact unit delta(xi_eta) = -(7-eta) of odd norm 63.
- Verified explicit Heegner point Y=((1-sqrt(-11))/2, -1-sqrt(-11)), exact [3]Y=(37/36, -1/2+(155/216)*sqrt(-11)) with odd denominator norm 275939 (ord_2 t([3]Y)=1), 60 newform Fourier coeffs (a_2=0), Herbrand quotient h(A^-_n)=2^n, and BSD odd-layer rank bound.
