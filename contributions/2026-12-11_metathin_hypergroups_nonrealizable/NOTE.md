# A class of metathin hypergroups that cannot be realized as association schemes (`arXiv:2612.17086`)

- **Cycle:** `#3617` | **Contrib:** `#28082` | **Sweep:** `#31413`
- **Opportunity ID:** `OPP-2026-12-11-30428`
- **Domain:** `Combinatorics (math.CO); Group Theory (math.GR)`
- **Python Verifier (`-W error`):** [`verify_metathin_hypergroups_nonrealizable.py`](./verify_metathin_hypergroups_nonrealizable.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c035065e341c014d9f63836866c1a8d1d7acaa98fbbf87c65c37a3dd33985622`
- **Lean 4.36.0 Module:** [`MetathinHypergroupsNonrealizable.lean`](./MetathinHypergroupsNonrealizable.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies metathin hypergroups with 3-dimensional thin residue V = (F_p)^3 and isomorphic quotient V over char p != 2: exact group/hypergroup orders (27 & 729 for p=3; 125 & 15625 for p=5), odd-characteristic invertibility of 2, involution freedom 2x=0 => x=0, and C(3,2)=3 alternating obstruction forms.

- Verified 3 exact-Q hypergroup-obstruction suites confirming F_p^3 thin-residue cardinalities, 2-torsion freedom for p odd, and 3-dimensional alternating bilinear basis
- Formalized 20 Init-only Lean 4.36.0 theorems including odd_characteristic_two_invertible, involution_free_mod3, and vector_dim_three_positive (ALL_ZERO_BAD)
