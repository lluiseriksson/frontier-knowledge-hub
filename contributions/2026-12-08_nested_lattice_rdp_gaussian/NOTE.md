# Nested Lattice Coding for Gaussian Rate-Distortion-Perception with Limited Common Randomness (`arXiv:2612.11440`)

- **Cycle:** `#1822` | **Contrib:** `#18333` | **Sweep:** `#19829`
- **Opportunity ID:** `OPP-2026-12-08-19859`
- **Domain:** `Information Theory & Lattice Coding (cs.IT)`
- **Python Verifier (`-W error`):** [`verify_nested_lattice_rdp_gaussian.py`](./verify_nested_lattice_rdp_gaussian.py) — `CHECKS=59`, `OVERALL: ALL PASS`, `CERT_SHA256=bba0404ce38a8dcb87e38e235ffbdd685b18cd858a87550800626bd067851af0`
- **Lean 4.36.0 Module:** [`lean/NestedLatticeRdpGaussian.lean`](./lean/NestedLatticeRdpGaussian.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Constructs nested lattice ensembles Lambda_{c,d} subset Lambda_{f,d} with Voronoi volume ratio m^d and excess RDP distortion D_0(R) + [sqrt(P_0(R,C)) - sqrt(P)]_+^2.

- Verified exact Q Voronoi volume ratios over D_4 and Z^d, unique m^d coset representative hashing, and squared-surplus RDP distortion monotonicity
- Formalized 20 Init-only Lean 4.36.0 theorems for nested volume-ratio monotonicity, zero-excess achievement when P >= P_0, and blocklength divisibility (ALL_ZERO_BAD)
