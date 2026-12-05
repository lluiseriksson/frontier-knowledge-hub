# Sweep #10373 — Complete Slices of MSL[1/e], Low Milnor-Witt Stems via kq & Rational Splitting (`arXiv:2606.05020`, Cycle #821)

- **Date:** 2026-12-05
- **Paper:** *Slices of the special linear algebraic cobordism spectrum*, `arXiv:2606.05020` (`Motivic Slice Filtration, MSL Cobordism & Very Effective Hermitian K-Theory`)
- **Contribution:** [#9911 — `contributions/2026-12-05_nandy_rondigs_zolotarev_msl_slices/NOTE.md`](../contributions/2026-12-05_nandy_rondigs_zolotarev_msl_slices/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-10403` | **Lemma ID:** `LEM-2026-12-05-333316180`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_nandy_rondigs_zolotarev_msl_slices.py`, `-W error`, 237 exact partition-diff/Witt-monomial/Chow-signature checks, sha256 `82096bb259bbe42b2ca0e2e9e908a5bcec7a4d3f1ba8407b3b98687ba6295aa3`) + Lean 4.36.0 (`NandyRondigsZolotarevMslSlices.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `82096bb259bbe42b2ca0e2e9e908a5bcec7a4d3f1ba8407b3b98687ba6295aa3`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Complete slice formula (Theorem thmintro.a): computes all s_q(MSL[1/e]) matching the topological MSU Adams-Novikov E_2-page via cofiber(eta) = MWL.
- Low Milnor-Witt stems (Theorem B): proves pi_{n+m,n}(MSL) ~= pi_{n+m,n}(kq) for m<=2 and surjection at m=3 with explicit Milnor K-theory kernel.
- Global rational decomposition (Theorem thm:rational_decomp): establishes MSL tensor Q = MQ[y_2,y_3,...] x WQ[u_4,u_8,...] over arbitrary qcqs schemes.
