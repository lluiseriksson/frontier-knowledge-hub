# Sweep #13404 — Hu-Kriz-Somberg-Zou (arXiv:2504.07064): Equivariant THH Operations & THH(THC(HF_p)) Fixed Points (`arXiv:2504.07064`, Cycle #1182)

- **Date:** 2026-12-06
- **Paper:** *Equivariant operations in topological Hochschild homology*, `arXiv:2504.07064` (`math.AT`)
- **Contribution:** [#12516 — `contributions/2026-12-06_hu_kriz_somberg_zou_equivariant_thh/NOTE.md`](../contributions/2026-12-06_hu_kriz_somberg_zou_equivariant_thh/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13434` | **Lemma ID:** `LEM-2026-12-06-333316541`
- **Verification:** **CLEAN PASS** — verify_hu_kriz_somberg_zou_equivariant_thh.py PASS 1122/1122 + HuKrizSombergZouTHH.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `544b4fa935b993c622d50321e60e0f3dfe0b72fe3c5a837e5c8050c84b9f54e8`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified divided-power associativity \gamma_a(\rho)\gamma_b(\rho) = C(a+b,a)\gamma_{a+b}(\rho) over Z and Z/p^r (p in {2,3,5}, r <= 4) with exact p-adic factorial nilpotency thresholds.
Checked graded Poincare symmetry between (THH(THC(HF_p)))^{Z/p^{r-1}}_* and TR(THC(HF_p))_* under exterior shift |q| = -1 and Milnor co-operation degree step |\tau_i| = |\xi_i| + 1.
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving topological degree additivity, exterior q^2 cancellation, Pascal binomial self-identities, and Witt/Milnor degree relations.
