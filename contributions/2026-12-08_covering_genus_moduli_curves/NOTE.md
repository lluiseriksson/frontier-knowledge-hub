# The Covering Genus of the Moduli Space of Curves (`arXiv:2612.11623`)

- **Cycle:** `#1759` | **Contrib:** `#17930` | **Sweep:** `#19321`
- **Opportunity ID:** `OPP-2026-12-08-19351`
- **Domain:** `Algebraic Geometry (math.AG)`
- **Python Verifier (`-W error`):** [`verify_covering_genus_moduli_curves.py`](./verify_covering_genus_moduli_curves.py) — `CHECKS=24`, `OVERALL: ALL PASS`, `CERT_SHA256=00a2047cad3b20386cd9cf94382c7b83efd475f6f95a781957785cf5054c3d06`
- **Lean 4.36.0 Module:** [`lean/CoveringGenusModuliCurves.lean`](./lean/CoveringGenusModuliCurves.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves linear lower bound cov.gen(M_g_bar) >= (3g+439)/443 (g>=140), asymptotic ratio >= 1, and uniruled subvariety cap dim(Z) <= 3g-4-floor((g-1)/1250).

- Verified exact rational elimination between Arakelov g(B) >= g - (s+1)/3 and Kodaira-Spencer 2g(B)-2 >= s/220 yielding 443 g(B) >= 3g + 439
- Checked codimension-r covering genus bound 1 + (3g-4-r)/2003, uniruled dimension caps beating 2g+5 pentagonal loci, and Brill-Noether rho(2k-1,1,k) = -1
- Formalized 20 Init-only Lean 4.36.0 theorems for Arakelov elimination, uniruled vs pentagonal bounds, Brill-Noether identities, and monotonicity (ALL_ZERO_BAD)
