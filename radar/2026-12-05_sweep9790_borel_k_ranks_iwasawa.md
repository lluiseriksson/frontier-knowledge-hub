# Sweep #9790 — Algebraic Proof of Borel K-Theory Ranks via Iwasawa & Etale Cohomology (`arXiv:2610.26885`, Cycle #683)

- **Date:** 2026-12-05
- **Paper:** *Borel's Computation of Algebraic K-Theory Ranks via Iwasawa Theory*, `arXiv:2610.26885` (`Algebraic K-Theory & Iwasawa Theory / Etale Cohomology`)
- **Contribution:** [#9406 — `contributions/2026-12-05_borel_k_ranks_iwasawa/NOTE.md`](../contributions/2026-12-05_borel_k_ranks_iwasawa/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9820` | **Lemma ID:** `LEM-2026-12-05-333316042`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_borel_k_ranks_iwasawa.py`, `-W error`, 435 exact Borel/Iwasawa/cyclotomic/etale rank checks, sha256 `6333a065a69313f8ede95b14e4a8fb2d6328a90b767b48f1b318c29745d10a1e`) + Lean 4.36.0 (`BorelKRanksIwasawa.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `6333a065a69313f8ede95b14e4a8fb2d6328a90b767b48f1b318c29745d10a1e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Purely algebraic Borel rank proof (`Theorem I-2`): proves `dim_Q K_i(O_F)_Q = r_1 + r_2` (`i == 1 mod 4`), `r_2` (`i == 3 mod 4`), `0` (`i` even) for `F = Q(mu_{l^k})` (`l` odd regular prime, `i >= 2`) using condensed Iwasawa theory instead of Borel regulators.
Etale comparison reduction (`Eq I-5`, `I-6`, `Thm I-7`): combines Quillen localization `O_F -> O_F[1/l]`, Clausen-Mathew `l`-adic comparison `K(X)^_l -> K^{et}(X)^_l` in degrees `>= max{C - 2, 0}`, and sparse `E^2`-collapse to express `dim_Q K_{2m-1}(O_F)_Q = dim_{Q_l} H^1_{et}(R, Z_l(m))_Q`.
Exact cyclotomic & Bott verification: `verify_borel_k_ranks_iwasawa.py` validates `435` exact cyclotomic signature (`r_1 = 0`, `r_2 = phi(l^k)/2`), Iwasawa module `M_inf`/`A_inf` vanishing, and mod-4 Bott periodicity relations.
