# Self-affine sets with distinct lower and upper box dimensions (`arXiv:2612.11237`)

- **Cycle:** `#1886` | **Contrib:** `#18397` | **Sweep:** `#19893`
- **Opportunity ID:** `OPP-2026-12-08-19923`
- **Domain:** `Fractal Geometry & Dynamical Systems (math.DS)`
- **Python Verifier (`-W error`):** [`verify_self_affine_box_dimensions.py`](./verify_self_affine_box_dimensions.py) — `CHECKS=82`, `OVERALL: ALL PASS`, `CERT_SHA256=e045abb270e7aa3f234150e9f58aed1bb4a53a83eff9fea83fdabebd03327b54`
- **Lean 4.36.0 Module:** [`lean/SelfAffineBoxDimensions.lean`](./lean/SelfAffineBoxDimensions.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Refutes folklore box-dimension existence via an explicit 1,048,607-map diagonal IFS F^{(t)} subset [0,2] x [0,1]^2 driven by Liouville parameter t = sum 2^{-5(j!)} (and d >= 4 uplift).

- Verified exact Q IFS cardinality 2^20 + 2^5 - 1 = 1,048,607, self-map invariance of corners into [0,2] x [0,1]^2, det diag(2^-5,2^-5,2^-10)=2^-20, and factorial Liouville scales 5*(j!)
- Formalized 20 Init-only Lean 4.36.0 theorems for IFS map count decomposition, super-exponential factorial exponent growth 5*(j+1)! = (j+1)*5*(j!), and strict dim_H < dim_B_low < dim_B_high (ALL_ZERO_BAD)
