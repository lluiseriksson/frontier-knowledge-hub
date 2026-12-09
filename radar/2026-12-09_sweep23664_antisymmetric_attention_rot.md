# Sweep #23664 — From Rest to Rotation: Antisymmetric Attention Creates Rotating Steady States in Mean-Field Transformer Dynamics (`arXiv:2612.10548`, Cycle #2543)

- **Date:** 2026-12-09
- **Paper:** *From Rest to Rotation: Antisymmetric Attention Creates Rotating Steady States in Mean-Field Transformer Dynamics*, `arXiv:2612.10548` (`Mean-Field Transformer Dynamics & Antisymmetric Attention (cs.LG)`)
- **Contribution:** [#21433 — `contributions/2026-12-09_antisymmetric_attention_rot/NOTE.md`](../contributions/2026-12-09_antisymmetric_attention_rot/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23569` | **Verifier SHA-256:** `6965e8890a05a1289c4d4bd5bb1810c7235335e48b43263011b83cd9d8731a52`
- **Verification:** **CLEAN PASS** — `python -W error verify_antisymmetric_attention_rot.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true AntisymmetricAttentionRot.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q skew-rotation orthogonality, energy evenness under eps -> -eps, and nonpositive Gibbs dissipation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including skew_quad_vanishes, skew_bilinear_antisymm, and energy_even_in_eps (ALL_ZERO_BAD)
