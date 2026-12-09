# Study of nuclear quantum effects in Watson-Crick base pairs (`arXiv:2612.10906`)

- **Cycle:** `#2360` | **Contrib:** `#20096` | **Sweep:** `#22147`
- **Opportunity ID:** `OPP-2026-12-09-22177`
- **Domain:** `Born-Oppenheimer Vibrational Hessian & Nuclear Quantum Effects (physics.chem-ph)`
- **Python Verifier (`-W error`):** [`verify_watson_crick_harmonic_hessian.py`](./verify_watson_crick_harmonic_hessian.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=05ebbb33674bec5fbd044e398e030175e887873bbb5b09688b4ff882d681f91b`
- **Lean 4.36.0 Module:** [`lean/WatsonCrickHarmonicHessian.lean`](./lean/WatsonCrickHarmonicHessian.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Watson-Crick Born-Oppenheimer harmonic Hessian lower bound V(R) >= V(R0), complete-the-square 2x2 PSD energy nonnegativity, and parity symmetry.

- Verified 3 exact-Q harmonic Hessian, 2x2 PSD minor determinant, and isotope zero-point energy drop certificates
- Formalized 20 Init-only Lean 4.36.0 theorems including hess2Quad_complete_sq, hess2Quad_nonneg_psd, and harmPot2_scale_disp (ALL_ZERO_BAD)
