# Sweep #9780 — Short Amitsur THH Descent Proof of the Generalized Segal Conjecture for C_p (`arXiv:2610.39440`, Cycle #673)

- **Date:** 2026-12-05
- **Paper:** *A short proof of the Segal conjecture for C_p*, `arXiv:2610.39440` (`Algebraic Topology & Equivariant Stable Homotopy / Cyclotomic THH`)
- **Contribution:** [#9396 — `contributions/2026-12-05_nikolaus_segal_conjecture_cp/NOTE.md`](../contributions/2026-12-05_nikolaus_segal_conjecture_cp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9810` | **Lemma ID:** `LEM-2026-12-05-333316032`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_nikolaus_segal_conjecture_cp.py`, `-W error`, 324 exact Amitsur/graph/monomial/Frobenius checks, sha256 `5aa7db05b00b787634eb6f2541c9f96d35afe9e1e16c1ec0d146cccacd43a9ff`) + Lean 4.36.0 (`NikolausSegalConjectureCp.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `5aa7db05b00b787634eb6f2541c9f96d35afe9e1e16c1ec0d146cccacd43a9ff`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Self-contained Segal conjecture proof (`Theorem main`): bypasses dual Steenrod algebra / Lin-Gunawardena / spoke-THH machinery entirely, requiring only Bokstedt periodicity `pi_* THH(F_p) = F_p[u]` and cyclotomic Frobenius `pi_* THH(F_p)^{t C_p} = F_p[x^{+-1}]`.
Equivariant graph model (`Lemma completion`): identifies `A_i` via `C_p`-spaces `T_i` (`i + 1` circles glued at `p`-th roots of unity), whose free `C_p`-orbits vanish under Tate leaving fixed monomials `Sigma^{2d rho_p} A_0 -> Sigma^{2d} A_0^{t C_p}` summing to the `I_i`-adic completion.
Inverse-limit Amitsur resolution (`Lemma completed-descent`): writing `C^bullet = R lim_n C_n^bullet` over faithfully flat `R_n = F_p[x^{+- p^n}] subset R` shows `R_n` vanishes asymptotically at every nonzero degree `2k` (`p^n > |k|`).
Instant `E_2` collapse: `H^s(pi_t(A_bullet^{t C_p}))` concentrates strictly at `(s, t) = (0, 0)`, forcing the unital Tate diagonal `F_p -> (F_p^{otimes p})^{t C_p}` to be an equivalence.
