# Quasifinite modules for polynomial ideals of differential operators on the circle (`arXiv:2612.17095`)

- **Cycle:** `#3613` | **Contrib:** `#27728` | **Sweep:** `#30964`
- **Opportunity ID:** `OPP-2026-12-11-30424`
- **Domain:** `Representation Theory (math.RT)`
- **Python Verifier (`-W error`):** [`verify_quasifinite_modules_diff_ops_circle.py`](./verify_quasifinite_modules_diff_ops_circle.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7854a9ee7827fe5a96307d14379312672f3e0f081ca92ad4ed937c315b503f50`
- **Lean 4.36.0 Module:** [`QuasifiniteModulesDiffOpsCircle.lean`](./QuasifiniteModulesDiffOpsCircle.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies classification of graded-simple quasifinite modules over G_p = D p(D) & central extension: Lie bracket gcd ideal span [G_{-T}, G_{T+r}] = G_r for 2*T > |rho - sigma|, uniform width s_p + 1 bound, gl_infty Cartan eigenvalues, and annihilator polynomial degree deg Q <= kappa*(dim M_j)*(dim M_{j+k}).

- Verified 3 exact-Q representation-theory suites confirming polynomial coset root span/width, gl_infty Cartan structure constants, and restricted dual character negation
- Formalized 20 Init-only Lean 4.36.0 theorems including bracket_width_exceeds_root_span, uniform_width_one_plus_sp, and annihilator_degree_bound (ALL_ZERO_BAD)
