# Sweep #13395 — Marcus Nicolas (arXiv:2504.18909): Symmetric Grothendieck-Witt Group over Local F_2-Rings (`arXiv:2504.18909`, Cycle #1173)

- **Date:** 2026-12-06
- **Paper:** *A presentation of the symmetric Grothendieck-Witt group of local rings over F_2*, `arXiv:2504.18909` (`math.KT`)
- **Contribution:** [#12507 — `contributions/2026-12-06_nicolas_symmetric_gw_local_rings_f2/NOTE.md`](../contributions/2026-12-06_nicolas_symmetric_gw_local_rings_f2/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-13425` | **Lemma ID:** `LEM-2026-12-06-333316532`
- **Verification:** **CLEAN PASS** — verify_nicolas_symmetric_gw_local_rings_f2.py PASS 541/541 + NicolasSymmetricGWLocalF2.lean 20 theorems BAD_AXIOMS=0 on OVH Limburgo (SHA-256 `fa50b991c4d7141c25d9d18416676d1fc554270d7da45f29d1e3d2909655f512`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Computed exact integer Smith Normal Form of the Even + Odd presentation directly on Z/4Z, Z/8Z, Z/16Z and F_2[x]/(x^n) (n=2..5), confirming exact match with Z (+) Z/4Z, Z (+) Z/4Z (+) Z/2Z, and Z (+) (Z/2Z)^{floor(n/2)}.
Verified unit closure of the three-term odd polynomials u, v, w and exact square-class preservation of the discriminant abcd(uvw)^2 across all cyclic unit tuples.
Formalized 20 constructive Lean 4.36.0 theorems covering odd-residue unit parity, squares mod 8, explicit Z/4Z and Z/8Z Even/Odd relations, and stabilization rank formulas.
