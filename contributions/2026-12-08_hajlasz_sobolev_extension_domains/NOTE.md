# Hajlasz Sobolev extension domains revisited (`arXiv:2612.11201`)

- **Cycle:** `#1892` | **Contrib:** `#18403` | **Sweep:** `#19899`
- **Opportunity ID:** `OPP-2026-12-08-19929`
- **Domain:** `Metric Measure Analysis & Sobolev Spaces (math.FA)`
- **Python Verifier (`-W error`):** [`verify_hajlasz_sobolev_extension_domains.py`](./verify_hajlasz_sobolev_extension_domains.py) — `CHECKS=80`, `OVERALL: ALL PASS`, `CERT_SHA256=b3db6a1b6188322bb8852b2a53244fd549e4f97306a5854b757ebffb6f34ca12`
- **Lean 4.36.0 Module:** [`lean/HajlaszSobolevExtensionDomains.lean`](./lean/HajlaszSobolevExtensionDomains.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Revisits M^{1,p}-extension domains on Q-doubling spaces via factor-5 Whitney coverings 5 r_i < dist < 15 r_i, bounded-support partitions, and HKT measure density lower bounds.

- Verified exact Q Whitney ball annulus ratios 5 r_i : 15 r_i and 2 r_i partition margins >= 3 r_i, Q-doubling powers 5^{-Q}, and two-hop Hajlasz gradient bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for Whitney factor-3 separation, two-hop Hajlasz slack dxz*gy + dzy*gx >= 0, and HKT density scaling (ALL_ZERO_BAD)
