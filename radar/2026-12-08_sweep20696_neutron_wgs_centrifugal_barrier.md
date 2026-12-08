# Sweep #20696 — Search for a new spin-dependent short-range interaction at the nanometer scale using Whispering Gallery States of neutrons (`arXiv:2612.11200`, Cycle #2244)

- **Date:** 2026-12-08
- **Paper:** *Search for a new spin-dependent short-range interaction at the nanometer scale using Whispering Gallery States of neutrons*, `arXiv:2612.11200` (`Neutron Whispering Gallery States & Short-Range Gravity (nucl-ex, hep-ph)`)
- **Contribution:** [#18910 — `contributions/2026-12-08_neutron_wgs_centrifugal_barrier/NOTE.md`](../contributions/2026-12-08_neutron_wgs_centrifugal_barrier/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20726` | **Verifier SHA-256:** `87f258d43b1c03eaba28ea3448ad709eaef60225eda6960d6b2ef9f763c356e0`
- **Verification:** **CLEAN PASS** — `python -W error verify_neutron_wgs_centrifugal_barrier.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true NeutronWgsCentrifugalBarrier.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q neutron WGS barrier setups confirming centrifugal linear shift and normalized state weights
- Formalized 20 Init-only Lean 4.36.0 theorems including centPotNum_nonpos_interior, centPotNum_mono_z, and totalWgsNum_mono (ALL_ZERO_BAD)
