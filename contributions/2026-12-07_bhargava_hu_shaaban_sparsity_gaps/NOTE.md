# On Sparsity Gaps in Symmetric Polynomial Factors (arXiv:2612.07697)

- **Authors:** Vishwas Bhargava, Ivan Hu, Ahmed Shaaban (`cs.CC`, `math.CO`)
- **Pure-stdlib zero-float verifier:** [verify_bhargava_hu_shaaban_sparsity_gaps.py](verify_bhargava_hu_shaaban_sparsity_gaps.py) — `35/35` exact-Q checks pass (`CERT_SHA256=b127eb5906f22e9f7296e412e843a8d17fd3e1c9b3cafc12ba7daa079d3197e4`).
  - Verifies exact sparse-polynomial examples `ex:vzGK` ($\|f\|=2^n$ vs $\|g\|=d^n$) and `ex:frobenius` ($\|f\|=n$ vs $\|g\|=\binom{n+p-2}{p-1}$ over $\mathbb{F}_p$), Newton polytope vertex/interior bounds (`prop:vertices-of-factors`, `prop:factor-sparsity-to-interior`), and symmetric char-0 cubic cancellation gaps.
- **Lean 4.36.0 kernel:** [BhargavaHuShaabanSparsityGaps.lean](lean/BhargavaHuShaabanSparsityGaps.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
