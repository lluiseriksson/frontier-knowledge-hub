# WeLD: Label-Free Distillation of Weak-Form Estimators for Physical World Models (`arXiv:2612.08407`)

- **Cycle:** `#3328` | **Contrib:** `#25913` | **Sweep:** `#28899`
- **Opportunity ID:** `OPP-2026-12-10-28804`
- **Domain:** `Machine Learning (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_weld_weak_form_distillation.py`](./verify_weld_weak_form_distillation.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2efd300448e1081536047e4099c2298cea296ac077aa8dcb8eb0851e1c8222b7`
- **Lean 4.36.0 Module:** [`WeldWeakFormDistillation.lean`](./WeldWeakFormDistillation.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact weighted weak-form Galerkin normal equations scale invariance & orthogonal excess R(th) - R(th_t) = (th - th_t)^T H (th - th_t) (prop:loss, prop:convex), spectral SNR map s_mk = q/(1+q) in [0, 1) (eq:snr-feat), and Empirical Bayes shrinkage 3/4 (eq:eb-decomp).

- Verified 3 exact-Q physics-informed ML suites confirming Galerkin scale invariance, SNR bounded mapping, and EB convex bias decomposition
- Formalized 20 Init-only Lean 4.36.0 theorems including eb_decomp_identity, snr_feature_strict_upper, and scale_invariance_mult (ALL_ZERO_BAD)
