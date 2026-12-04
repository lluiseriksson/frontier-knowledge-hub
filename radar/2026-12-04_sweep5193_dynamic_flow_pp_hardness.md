# Sweep #5193 — Bounded-Cost Dynamic Flow Fixed-Graph PP-Hardness (`arXiv:2612.05707`, Cycle #382)

- **Date:** 2026-12-04
- **Paper:** *Hardness of the Bounded-Cost Dynamic Flow Problem in a Fixed Graph*, `arXiv:2612.05707` (`cs.CC`)
- **Contribution:** [#5047 — `contributions/2026-12-04_dynamic_flow_pp_hardness/NOTE.md`](../contributions/2026-12-04_dynamic_flow_pp_hardness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5218` | **Lemma ID:** `LEM-2026-12-04-333315742`
- **Verification:** **CLEAN PASS** — Pure-int/Fraction MajoritySat->base-4 Z(w) equivalence, P(z) signed-sum A(alpha)=C-2Z(w), Alg 1 coprimality, & full residue walks all pass (SHA-256 `cac92226d946beba148fc0f4d75ef500151aa4086cf659ee2d3f19eccf40938e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Exhaustively verified NAND equation y1+y2+2*y3+y4=1 over {-1,+1}^4 and compiled YES/NO MajoritySat circuits into base-4 vectors w, verifying <b,x>=b* residual cascade and Z(w) = 2 * #SAT bit-for-bit.
- Verified 2^{ell+1}-element multiset U, piecewise O*(z+1)-O*(z) = 4z-2, quadratic closed form P(z) = 12L^2 + 6z^2 + 2*(1-1_{z=0}), and exact signed-sum identity A(alpha) = C - 2 Z(w).
- Verified Algorithm 1 invariants gcd(M_k, d_k)=1 and kappa_k < M_k/2 up to sigma=20, and executed full [M-1]_0 walks on sigma=2 instances proving periodicity, half-period antisymmetry, balanced plateaus |I_gamma|, and |T/Q - A(alpha)| < 1.
- Verified YES/NO PP-threshold separation Gamma+T vs B alongside a 20-theorem constructive Lean 4.36.0 proof (0 Classical.choice) -> 6,600 cumulative verified theorems milestone.
