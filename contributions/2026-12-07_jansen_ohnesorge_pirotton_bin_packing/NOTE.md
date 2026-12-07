# Linear Configuration Support for Additive-One Bin Packing (arXiv:2612.07749)

- **Authors:** Klaus Jansen, Felix Ohnesorge, Lis Pirotton (`cs.CC`, `cs.DS`)
- **Pure-stdlib zero-float verifier:** [verify_jansen_ohnesorge_pirotton_bin_packing.py](verify_jansen_ohnesorge_pirotton_bin_packing.py) — `46/46` exact rational determinant, Cramer, Kleitman, and rank-matching checks pass (`CERT_SHA256=0e488a4b14fb871e867f8d667fdeab5ca6e509f99aec400e005ae52158557b77`).
  - Verifies Kleitman's bounded symmetric-difference inequality (`prop:kleitman`) against extremal Hamming balls for $|N|=4..7$.
  - Verifies Lemma `lem:staircase` rank-monotone matching, Lemma `lem:maxdet` exact $\mathbb{Q}$-Gaussian maximum-determinant Cramer coordinate bound $|\lambda_{\ell,i}| \le 1$, and exact rational `OPT + 1` bin-packing configuration support $\le 33(d+1) + 1$ (`thm:main`).
- **Lean 4.36.0 kernel:** [JansenOhnesorgePirottonBinPacking.lean](lean/JansenOhnesorgePirottonBinPacking.lean) — `20/20` constructive zero-import theorems (`BAD_AXIOMS=0`, zero `sorry`, zero warnings).
