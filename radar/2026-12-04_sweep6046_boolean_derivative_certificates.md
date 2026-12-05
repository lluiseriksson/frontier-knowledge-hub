# Sweep #6046 — Boolean Derivative Certificates & Maximal ANF Terms (`arXiv:2611.38941`, Cycle #416)

- **Date:** 2026-12-04
- **Paper:** *Boolean Derivative Certificates and Maximal ANF Terms*, `arXiv:2611.38941` (`cs.CC`)
- **Contribution:** [#5870 — `contributions/2026-12-04_boolean_derivative_certificates/NOTE.md`](../contributions/2026-12-04_boolean_derivative_certificates/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-6071` | **Lemma ID:** `LEM-2026-12-04-333315776`
- **Verification:** **CLEAN PASS** — OVERALL: ALL PASS (python -W error, zero floats, 20 Lean thms, 0 sorry, 0 Classical.choice) (SHA-256 `3d05bba36f1cf376567cbe33aa4fb9f5b75868d204ef5ca790978953e10ab5e1`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified pointwise equality of subcube-parity Boolean derivatives D_S f and ANF projection across all 2^n inputs on 8 exact truth-table benchmarks.
Confirmed D_S f === 1 iff S is a maximal element of supp(f), yielding Delta_partial = inf iff f is constant (0 or 1).
Verified the fixed-K TAUT -> BCD_K and k=n SAT -> BCD_n complexity reductions plus 20 pure Lean 4.36.0 theorems (0 Classical.choice).
