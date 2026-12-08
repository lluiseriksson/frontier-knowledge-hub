# Search for a new spin-dependent short-range interaction at the nanometer scale using Whispering Gallery States of neutrons (`arXiv:2612.11200`)

- **Cycle:** `#2244` | **Contrib:** `#18910` | **Sweep:** `#20696`
- **Opportunity ID:** `OPP-2026-12-08-20726`
- **Domain:** `Neutron Whispering Gallery States & Short-Range Gravity (nucl-ex, hep-ph)`
- **Python Verifier (`-W error`):** [`verify_neutron_wgs_centrifugal_barrier.py`](./verify_neutron_wgs_centrifugal_barrier.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=87f258d43b1c03eaba28ea3448ad709eaef60225eda6960d6b2ef9f763c356e0`
- **Lean 4.36.0 Module:** [`lean/NeutronWgsCentrifugalBarrier.lean`](./lean/NeutronWgsCentrifugalBarrier.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies centrifugal effective potential m v^2 z / R velocity-inversion symmetry, depth monotonicity, interior vs exterior sign separation, and probability normalization.

- Verified 3 exact-Q neutron WGS barrier setups confirming centrifugal linear shift and normalized state weights
- Formalized 20 Init-only Lean 4.36.0 theorems including centPotNum_nonpos_interior, centPotNum_mono_z, and totalWgsNum_mono (ALL_ZERO_BAD)
