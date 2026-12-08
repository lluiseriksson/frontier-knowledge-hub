# Sweep #19321 — The Covering Genus of the Moduli Space of Curves (`arXiv:2612.11623`, Cycle #1759)

- **Date:** 2026-12-08
- **Paper:** *The Covering Genus of the Moduli Space of Curves*, `arXiv:2612.11623` (`Algebraic Geometry (math.AG)`)
- **Contribution:** [#17930 — `contributions/2026-12-08_covering_genus_moduli_curves/NOTE.md`](../contributions/2026-12-08_covering_genus_moduli_curves/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19351` | **Verifier SHA-256:** `00a2047cad3b20386cd9cf94382c7b83efd475f6f95a781957785cf5054c3d06`
- **Verification:** **CLEAN PASS** — `python -W error verify_covering_genus_moduli_curves.py` -> `CHECKS=24`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CoveringGenusModuliCurves.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact rational elimination between Arakelov g(B) >= g - (s+1)/3 and Kodaira-Spencer 2g(B)-2 >= s/220 yielding 443 g(B) >= 3g + 439
- Checked codimension-r covering genus bound 1 + (3g-4-r)/2003, uniruled dimension caps beating 2g+5 pentagonal loci, and Brill-Noether rho(2k-1,1,k) = -1
- Formalized 20 Init-only Lean 4.36.0 theorems for Arakelov elimination, uniruled vs pentagonal bounds, Brill-Noether identities, and monotonicity (ALL_ZERO_BAD)
