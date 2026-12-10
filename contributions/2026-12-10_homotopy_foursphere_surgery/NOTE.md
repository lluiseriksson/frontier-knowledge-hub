# Homotopy four-spheres, projective planes, and circle surgery (`arXiv:2612.08655`)

- **Cycle:** `#3249` | **Contrib:** `#25504` | **Sweep:** `#28375`
- **Opportunity ID:** `OPP-2026-12-10-28280`
- **Domain:** `Geometric Topology (math.GT)`
- **Python Verifier (`-W error`):** [`verify_homotopy_foursphere_surgery.py`](./verify_homotopy_foursphere_surgery.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8a19306bd29f3a809d60d7ac842b468490fb0d19cdeb434ae23d31c7f6cef213`
- **Lean 4.36.0 Module:** [`HomotopyFoursphereSurgery.lean`](./HomotopyFoursphereSurgery.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Mayer-Vietoris boundary gluing chi((S^1 x D^3) cup (D^2 x S^2)) = 2 = chi(S^4) and connected-sum invariance (eq:boundary), blow-down second Betti reduction b_2 = k - r (recover, definite), and g-circle surgery handle cancellation chi(H_g) + 2g = 2 (cancel).

- Verified 3 exact 4-manifold topological invariant suites confirming S^4 surgery Euler characteristic chi=2, blow-down Betti decompositions, and free-basis handle cancellations
- Formalized 20 Init-only Lean 4.36.0 theorems including blowdown_strict_decrease, handle_cancellation_euler, and connected_sum_euler_shift (ALL_ZERO_BAD)
