# Sweep #12460 — Qin-Wang (arXiv:2506.03952): Homotopy Rota-Baxter to Pre-CY & Double Poisson Algebras (`arXiv:2506.03952`, Cycle #1128)

- **Date:** 2026-12-06
- **Paper:** *From homotopy Rota-Baxter algebras to Pre-Calabi-Yau and homotopy double Poisson algebras*, `arXiv:2506.03952` (`math.KT`)
- **Contribution:** [#11665 — `contributions/2026-12-06_qin_wang_homotopy_rb_precy_poisson/NOTE.md`](../contributions/2026-12-06_qin_wang_homotopy_rb_precy_poisson/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12490` | **Lemma ID:** `LEM-2026-12-06-333316487`
- **Verification:** **CLEAN PASS** — 539 zero-float Rota-Baxter, AYBE, & double Poisson checks pass (SHA-256 `acc1c7d087ebc80fdd82b99d088995bf356f9b3f2321038aaebfef69008b7af5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact weight-0 polynomial integral Rota-Baxter identity on Q[x]/(x^6) and weight-+-1 subalgebra-splitting Rota-Baxter identities on M_3(Q).
Verified the Associative Yang-Baxter Equation r_13 r_12 - r_12 r_23 + r_23 r_13 = 0 identically across all 64 tensor entries in M_2(Q)^3.
Verified Van den Bergh double skew-symmetry, right double Leibniz, and double Jacobi identities on Q[x]/(x^4), plus formalized 20 constructive Lean 4.36.0 theorems including arbitrary-entry weight-+-1 UpperTri2 Rota-Baxter proofs.
