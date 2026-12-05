# Sweep #9284 — Average-Case Hardness of Subset Sum in Groups of Units from Worst-Case Lattices (`arXiv:2611.37908`, Cycle #631)

- **Date:** 2026-12-05
- **Paper:** *Average-Case Hardness of the Subset Sum Problem in Groups of Units (arXiv:2611.37908)*, `arXiv:2611.37908` (`Cryptography & Lattice Complexity / Subset Sum`)
- **Contribution:** [#8950 — `contributions/2026-12-05_subset_sum_units_lattice_hardness/NOTE.md`](../contributions/2026-12-05_subset_sum_units_lattice_hardness/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-9314` | **Lemma ID:** `LEM-2026-12-05-333315990`
- **Verification:** **CLEAN PASS** — OVH Python (python -W error verify_subset_sum_units_lattice_hardness.py) passed 320 exact universal-hashing second-moment, planted-SSP-to-GSIS reduction, and CRT prime-band rank checks (`CERT_SHA256=9421e6b0f1d8a5d0fa0ed509c1c6a71eb1fc169b1324bbcd55d90055ec35d711`); Lean 4.36.0 (`SubsetSumUnitsLatticeHardness.lean`) typechecked 20 theorems cleanly with -DwarningAsError=true and 0 forbidden axioms. (SHA-256 `9421e6b0f1d8a5d0fa0ed509c1c6a71eb1fc169b1324bbcd55d90055ec35d711`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact rational enumeration over U(15), U(21), U(35) proved 1/N collision universality, quotient rank |U(n)/U(n)^2| = 4, and second-moment LHL variance (N-1)/(N*2^k) across all pairs b.
Checked planted-SSP-to-GSIS relation z=(x_1,...,x_k,1) norm bound ||z||_2^2 <= k+1, squared density thresholds, and explicit [d^4, 2d^4] rank-d prime bands for d=3..12.
Lean 4 SubsetSumUnitsLatticeHardness.lean verified 20 theorems (zero bad axioms, CERT_SHA256 9421e6b0f1d8a5d0fa0ed509c1c6a71eb1fc169b1324bbcd55d90055ec35d711).
