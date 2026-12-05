# Sweep #9313 — RO(C_{p^n})-Graded Tambara Functor & Tate Compression of Perfectoid THH (`arXiv:2611.26155`, Cycle #660)

- **Date:** 2026-12-05
- **Paper:** *The RO(C_{p^n})-graded Tambara functor of perfectoid THH*, `arXiv:2611.26155` (`Algebraic Topology & p-Adic Hodge Theory / Equivariant Cyclotomic Spectra`)
- **Contribution:** [#8979 — `contributions/2026-12-05_perfectoid_thh_ro_tambara/NOTE.md`](../contributions/2026-12-05_perfectoid_thh_ro_tambara/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9343` | **Lemma ID:** `LEM-2026-12-05-333316019`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_perfectoid_thh_ro_tambara.py`, `-W error`, 410 exact Tate/Witt/representation checks, sha256 `228eb61f71f4ec13effcd46b24db04c98a7c8c055532713e0136c4478b3fbade`) + Lean 4.36.0 (`PerfectoidThhRoTambara.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `228eb61f71f4ec13effcd46b24db04c98a7c8c055532713e0136c4478b3fbade`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Tate compression fiber decomposition (`prop:compression`, `eq:tate-compression`): boundedness below of `Phi^{C_{p^i}}(S^V ^ X_R)` reduces `S^V ^ THH(R; Z_p)` cleanly to an `(n+1)`-vertex, `n`-edge homotopy pullback via incidence map `Delta`.
Complete `RO(C_{p^n})`-Tambara operations (`thm:main`): determines products, `res`, `tr`, Weyl conjugations, genuine norms `N^H_K`, and `R_{cyc}` across all subgroups `H <= C_{p^n}` and virtual degrees, resolving odd-sign multiplicities at `p = 2` via natural (`dim V^H` even) vs shifted parities.
Perfect prism & Breuil-Kisin grading (`sec:introduction`): over `p`-torsionfree perfectoid rings `(A = W(R^flat), I_0 = ker theta, I_j = phi^j(I_0))`, `pi_2 TP = B` and `pi_2 TC^- = I_0 B` lift cleanly to `pi_V^{C_{p^n}}`.
Finite-cyclic `TR` tower (`thm:main`): over perfect `F_p`-algebras `pi_0 TR^{n+1}(R; Z_p) ~ W_{n+1}(R)` extends via `HZ` Euler localization while `(F, R, V)` match `(res, R_{cyc}, tr)` cleanly.
