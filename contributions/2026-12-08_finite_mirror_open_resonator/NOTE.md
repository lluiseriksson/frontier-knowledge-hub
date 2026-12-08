# Theory of finite-mirror effects in open optical resonators (`arXiv:2612.11550`)

- **Cycle:** `#1992` | **Contrib:** `#18503` | **Sweep:** `#19999`
- **Opportunity ID:** `OPP-2026-12-08-20029`
- **Domain:** `Quantum & Open Cavity Optics (physics.optics)`
- **Python Verifier (`-W error`):** [`verify_finite_mirror_open_resonator.py`](./verify_finite_mirror_open_resonator.py) — `CHECKS=11`, `OVERALL: ALL PASS`, `CERT_SHA256=bde799392af97ce2959ed01c755e70373afdd6b02a2b644f45ea83b65f91ad9c`
- **Lean 4.36.0 Module:** [`lean/FiniteMirrorOpenResonator.lean`](./lean/FiniteMirrorOpenResonator.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves finite-mirror spillover loss factor (1-I)/(1-2I) = 1 + I/(1-2I) > 1, monotonic imaginary resonance damping Im(dk) > 0, and Dicke norm conservation.

- Verified 11 exact-Q finite-mirror logarithmic loss envelopes, Purcell cooperativity scaling, and N-emitter Dicke norm sums
- Formalized 20 Init-only Lean 4.36.0 theorems including mirror_excess_eq, mirrorNum_gt_denom, and kappaShift_additive (ALL_ZERO_BAD)
