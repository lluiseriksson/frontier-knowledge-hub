# Machine-Checked Single-Seed Procedural XOR and Complete Two-Input Boolean Expressivity in Lean 4 (`arXiv:2612.10752`)

- **Cycle:** `#2442` | **Contrib:** `#20568` | **Sweep:** `#22674`
- **Opportunity ID:** `OPP-2026-12-09-22264`
- **Domain:** `Affine XOR/XNOR Impossibility & Complex Quadratic Maps (cs.LG, cs.LO, cs.NE)`
- **Python Verifier (`-W error`):** [`verify_affine_xor_impossibility_quadro.py`](./verify_affine_xor_impossibility_quadro.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2213e9ddd8b38f4bf82bb46be6069f269fb3d3931a9b9b101261de80d5f1d780`
- **Lean 4.36.0 Module:** [`lean/AffineXorImpossibilityQuadro.lean`](./lean/AffineXorImpossibilityQuadro.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Minsky-Papert affine XOR/XNOR impossibility on both {-1,+1}^2 and {0,1}^2 with sharp 3/4 ceiling and z^2 + c norm identity.

- Verified 3 exact-Q exhaustive 3/4 affine XOR ceiling, Quadro complex quadratic iteration, and diagonal sum invariant checks
- Formalized 20 Init-only Lean 4.36.0 theorems including xor_centered_inconsistent, xor_zero_one_inconsistent, and quad_norm_sq_identity (ALL_ZERO_BAD)
