# Sympathetic Cooling at an Exceptional Point (`arXiv:2612.15413`)

- **Cycle:** `#3428` | **Contrib:** `#26798` | **Sweep:** `#29889`
- **Opportunity ID:** `OPP-2026-12-11-29794`
- **Domain:** `Quantum Physics (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_exceptional_point_sympathetic_cooling.py`](./verify_exceptional_point_sympathetic_cooling.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=a0212ad3514441d67ea4657aaa9eab1ddac1a860c4af7bb9e52db02a2b343677`
- **Lean 4.36.0 Module:** [`ExceptionalPointSympatheticCooling.lean`](./ExceptionalPointSympatheticCooling.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies resonant two-mode exceptional-point cooling optimality gamma_cool = kappa/2 = 2*G at kappa = 4*G vs overdamped exact Pythagorean kappa = 5*G (gamma_cool = G < 2*G) (eq:cooling), master-equation thermal rate gap gamma_{a down} - gamma_{a up} = kappa (eq:Srates), and discriminant sign flip u = G^2 - kappa^2/16 (eq:M).

- Verified 3 exact-Q exceptional-point suites confirming EP cooling peak 2*G at kappa=4*G, overdamped turnover via kappa=5*G Pythagorean triple, and Lindblad thermal balance
- Formalized 20 Init-only Lean 4.36.0 theorems including ep_threshold_u_zero, overdamped_cooling_strictly_below_ep, and underdamped_discriminant_pos (ALL_ZERO_BAD)
