# Sweep #5171 — Zeros of Drinfeld Eisenstein Series (`arXiv:2612.04635`, Cycle #360)

- **Date:** 2026-12-04
- **Paper:** *On the zeros of certain Drinfeld Eisenstein series for non-principal congruence subgroup*, `arXiv:2612.04635` (`math.NT`)
- **Contribution:** [#5025 — `contributions/2026-12-04_drinfeld_eisenstein_zeros/NOTE.md`](../contributions/2026-12-04_drinfeld_eisenstein_zeros/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5196` | **Lemma ID:** `LEM-2026-12-04-333315720`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float finite-field F_q, F_q[T], Carlitz & coset verifier (SHA-256 `657cd11afaa02e243160a19f53ffab76c5d1fdecd22b9423fb57e5d1c4ad9757`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively verified Prop. group character sums (66 checks) & cyclic complement products (1556 checks) across F_q for q in {3,4,5,7,8,9}.
- Verified truncated Carlitz e_C(log_C(Z))=Z mod Z^{q^3} in F_q(T) (18 checks) and Lemma calculation polynomial collapse in F_q[T] (8 checks).
- Verified Thm. zeros Hensel separability, multiplicities (q^h-1)(q-2) and q^h-q, and 72 Gamma(N)\\Gamma_0(N) cosets over F_3[T]/(T^2-1) (catching g_1|u_2 notation slip at chapter4.tex line 572).
