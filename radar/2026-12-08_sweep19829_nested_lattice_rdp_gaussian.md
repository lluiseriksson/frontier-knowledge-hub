# Sweep #19829 — Nested Lattice Coding for Gaussian Rate-Distortion-Perception with Limited Common Randomness (`arXiv:2612.11440`, Cycle #1822)

- **Date:** 2026-12-08
- **Paper:** *Nested Lattice Coding for Gaussian Rate-Distortion-Perception with Limited Common Randomness*, `arXiv:2612.11440` (`Information Theory & Lattice Coding (cs.IT)`)
- **Contribution:** [#18333 — `contributions/2026-12-08_nested_lattice_rdp_gaussian/NOTE.md`](../contributions/2026-12-08_nested_lattice_rdp_gaussian/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19859` | **Verifier SHA-256:** `bba0404ce38a8dcb87e38e235ffbdd685b18cd858a87550800626bd067851af0`
- **Verification:** **CLEAN PASS** — `python -W error verify_nested_lattice_rdp_gaussian.py` -> `CHECKS=59`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NestedLatticeRdpGaussian.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q Voronoi volume ratios over D_4 and Z^d, unique m^d coset representative hashing, and squared-surplus RDP distortion monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems for nested volume-ratio monotonicity, zero-excess achievement when P >= P_0, and blocklength divisibility (ALL_ZERO_BAD)
