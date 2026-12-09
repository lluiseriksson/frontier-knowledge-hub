# Sweep #22674 — Machine-Checked Single-Seed Procedural XOR and Complete Two-Input Boolean Expressivity in Lean 4 (`arXiv:2612.10752`, Cycle #2442)

- **Date:** 2026-12-09
- **Paper:** *Machine-Checked Single-Seed Procedural XOR and Complete Two-Input Boolean Expressivity in Lean 4*, `arXiv:2612.10752` (`Affine XOR/XNOR Impossibility & Complex Quadratic Maps (cs.LG, cs.LO, cs.NE)`)
- **Contribution:** [#20568 — `contributions/2026-12-09_affine_xor_impossibility_quadro/NOTE.md`](../contributions/2026-12-09_affine_xor_impossibility_quadro/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22264` | **Verifier SHA-256:** `2213e9ddd8b38f4bf82bb46be6069f269fb3d3931a9b9b101261de80d5f1d780`
- **Verification:** **CLEAN PASS** — `python -W error verify_affine_xor_impossibility_quadro.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AffineXorImpossibilityQuadro.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q exhaustive 3/4 affine XOR ceiling, Quadro complex quadratic iteration, and diagonal sum invariant checks
- Formalized 20 Init-only Lean 4.36.0 theorems including xor_centered_inconsistent, xor_zero_one_inconsistent, and quad_norm_sq_identity (ALL_ZERO_BAD)
