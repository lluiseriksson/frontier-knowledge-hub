# Sweep #13405 — Bravo (arXiv:2504.06233): Homology of SU_3 Group Schemes over Polynomial Rings (`arXiv:2504.06233`, Cycle #1183)

- **Date:** 2026-12-06
- **Paper:** *On the homology of special unitary groups over polynomial rings*, `arXiv:2504.06233` (`math.GR`)
- **Contribution:** [#12517 — `contributions/2026-12-06_bravo_homology_su3_polynomial_rings/NOTE.md`](../contributions/2026-12-06_bravo_homology_su3_polynomial_rings/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13435` | **Lemma ID:** `LEM-2026-12-06-333316542`
- **Verification:** **CLEAN PASS** — verify_bravo_homology_su3_polynomial_rings.py PASS 1578/1578 + BravoHomologySU3Poly.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `46967a74ade3ac91ec550554e55b6218bde72007aa98825c5a92a2d95f216f02`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Constructed and verified exact conjugation homomorphisms SL_2(F_q) -> SO(2xz+y^2)(F_q) matching group orders q*(q^2-1)/2 = |PSL_2(F_q)| for q in {3,5,7} and exact rational matrices over Q.
Checked SU_3(h_R) Siegel unipotent matrices u(alpha, beta) satisfying u^dagger J u = J iff beta + bar(beta) + alpha*bar(alpha) = 0 over F_p[t][sqrt(t)]/(t^3).
Formalized 20 constructive zero-axiom Lean 4.36.0 theorems proving quadratic Galois conjugation/norm multiplicativity, Siegel unipotent admissibility, and traceless 2x2 form preservation.
