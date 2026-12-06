# Sweep #12927 — Assaf-Brandt-Bruce-Chan-Vlad (arXiv:2505.10504): Tropicalizations of Locally Symmetric Varieties (`arXiv:2505.10504`, Cycle #1150)

- **Date:** 2026-12-06
- **Paper:** *Tropicalizations of locally symmetric varieties*, `arXiv:2505.10504` (`math.AG`)
- **Contribution:** [#12064 — `contributions/2026-12-06_assaf_et_al_tropical_locally_symmetric_varieties/NOTE.md`](../contributions/2026-12-06_assaf_et_al_tropical_locally_symmetric_varieties/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12957` | **Lemma ID:** `LEM-2026-12-06-333316509`
- **Verification:** **CLEAN PASS** — verify_assaf_et_al_tropical_locally_symmetric_varieties.py PASS 155/155 + AssafTropicalLocallySymmetric.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `70dd0400ff588428f4ce0a3d39e22dd267af75e0ba4799104fc8567c691b4abf`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact positive integrality of pi_{g,g,m} across 48 level-genus pairs including pi_{2,2,3}=40, pi_{2,2,4}=120, and pi_{g,g,2}=prod_{i=1}^g(2^i+1).
Computed exterior algebra dimensions dim Omega^k_can generated in degrees 4j+1 and verified virtual cohomological codimension conservation (n+1)^2-(n+1)-(2n+k) = n^2-n-k.
Formalized 20 constructive Lean 4.36.0 theorems proving dim A_g recurrences, exact pi_{g,g,m} checks, 4j+1 mod-4 periodicity, and spectral shift codimension invariance.
