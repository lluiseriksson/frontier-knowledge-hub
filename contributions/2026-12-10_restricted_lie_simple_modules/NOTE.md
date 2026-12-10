# Simple modules of restricted Lie algebras (`arXiv:2612.08351`)

- **Cycle:** `#3340` | **Contrib:** `#25925` | **Sweep:** `#28911`
- **Opportunity ID:** `OPP-2026-12-10-28816`
- **Domain:** `Representation Theory / Rings and Algebras (math.RT; math.RA)`
- **Python Verifier (`-W error`):** [`verify_restricted_lie_simple_modules.py`](./verify_restricted_lie_simple_modules.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=0a1e5270ef2b2a3c22b3817ed8e5f8ef036c3a15c61f8d9e1ae415d52bf11702`
- **Lean 4.36.0 Module:** [`RestrictedLieSimpleModules.lean`](./RestrictedLieSimpleModules.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies characteristic-p Jacobson p-map addition & ad(P(x)) = (ad x)^p in gl_2(F_2) and gl_2(F_3) (eq:pmap-axioms), central nilpotence (z - chi(z))^p = z^p - chi(z)^p mod p for p in {2, 3, 5} (eq:central-nilp), and orthogonal codimension rule = 2 (eq:perp-rules).

- Verified 3 exact modular-Lie representation suites confirming Jacobson p-map axioms over F_2/F_3, central nilpotence over F_p, and perp codimension 2
- Formalized 20 Init-only Lean 4.36.0 theorems including morita_dimension_shift, orthogonal_perp_dim_complement, and semilinear_shift_preserved (ALL_ZERO_BAD)
