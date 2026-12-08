# Sweep #18188 — One-Half Threshold for Renyi Local Additivity (`arXiv:2612.06433`, Cycle #1516)

- **Date:** 2026-12-08
- **Paper:** *The One Half Threshold for Local Additivity of Renyi Output Entropy*, `arXiv:2612.06433` (`Quantum Information Theory / Channel Additivity (quant-ph, math-ph)`)
- **Contribution:** [#17016 — `contributions/2026-12-08_renyi_one_half_local_additivity/NOTE.md`](../contributions/2026-12-08_renyi_one_half_local_additivity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18218` | **Lemma ID:** `LEM-2026-12-08-333316875`
- **Verification:** **CLEAN PASS** — python -W error verify_renyi_one_half_local_additivity.py -> CHECKS=340/340, OVERALL: ALL PASS; lean -DwarningAsError=true RenyiOneHalfLocalAdditivity.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `f807fb3e7f175aca807867751ea4b4c814678e4e2d486fc7695d650e91552506`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact spectral divided-difference algebra g_p - e_p = m_p, g_p + e_p = a_p, and sign switch m_p(t,t) = (p-1)t^{p-2} at p=1 (alpha=1/2)
Exact rational evaluation of 2D subspace in M_3(C) counterexample at alpha=1/4, 1/6 showing C_{X_0}(Y)=0, positive factor Hessian N*A - q > 0, and negative tensor-square Hessian N^2*L - q^2 < 0
Verification of matrix-size 3 optimality vs M_2(C) non-existence and p >= 1 curvature positivity
