# Sweep #23680 — MolREA: Reaction-Effect Augmented Molecular Representation Learning for Property Prediction (`arXiv:2612.10485`, Cycle #2559)

- **Date:** 2026-12-09
- **Paper:** *MolREA: Reaction-Effect Augmented Molecular Representation Learning for Property Prediction*, `arXiv:2612.10485` (`Molecular Reaction Representation Learning & Masked Attention (cs.LG)`)
- **Contribution:** [#21449 — `contributions/2026-12-09_molrea_masked_reaction_attn/NOTE.md`](../contributions/2026-12-09_molrea_masked_reaction_attn/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23585` | **Verifier SHA-256:** `9d068e42f41071860d9dc3d3dbf406f715ee0d14dc6dfb8dbec28749ba6a17f5`
- **Verification:** **CLEAN PASS** — `python -W error verify_molrea_masked_reaction_attn.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MolreaMaskedReactionAttn.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q masked simplex conservation, reaction delta path telescoping, and convex mean pooling checks
- Formalized 20 Init-only Lean 4.36.0 theorems including reaction_delta_antisymm, reaction_delta_telescoping, and padded_position_zero (ALL_ZERO_BAD)
