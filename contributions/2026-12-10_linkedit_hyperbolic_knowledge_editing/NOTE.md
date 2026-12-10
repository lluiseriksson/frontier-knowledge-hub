# LinkEdit: Linking Edited Facts with Internal Beliefs for Knowledge Editing (`arXiv:2612.09853`)

- **Cycle:** `#2808` | **Contrib:** `#23198` | **Sweep:** `#25709`
- **Opportunity ID:** `OPP-2026-12-10-25614`
- **Domain:** `Hyperbolic Representation & LLM Knowledge Editing, LinkEdit (cs.CL, cs.LG)`
- **Python Verifier (`-W error`):** [`verify_linkedit_hyperbolic.py`](./verify_linkedit_hyperbolic.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9e336a092f3ca28f486f9c373956f3a8749a2c037f7d3e0b8b191ebd4a5cf63d`
- **Lean 4.36.0 Module:** [`lean/LinkEditHyperbolic.lean`](./lean/LinkEditHyperbolic.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies algebraic hyperbolic entailment cone inequality (1 >= 3/4 in vs 0 < 3/4 out), HG-OPSD loss (3175/2508), and zero angular distortion under radial Poincare map.

- Verified 3 exact-Q suites covering polynomial Poincare cone criterion, weighted HG-OPSD semantic/prob gates, and collinear Cauchy-Schwarz zero distortion
- Formalized 20 Init-only Lean 4.36.0 theorems including dot2_sub_right, cauchy_schwarz_lagrange_diff, and opsd_denom_pos (ALL_ZERO_BAD)
