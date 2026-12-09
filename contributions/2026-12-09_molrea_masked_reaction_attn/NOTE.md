# MolREA: Reaction-Effect Augmented Molecular Representation Learning for Property Prediction (`arXiv:2612.10485`)

- **Cycle:** `#2559` | **Contrib:** `#21449` | **Sweep:** `#23680`
- **Opportunity ID:** `OPP-2026-12-09-23585`
- **Domain:** `Molecular Reaction Representation Learning & Masked Attention (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_molrea_masked_reaction_attn.py`](./verify_molrea_masked_reaction_attn.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9d068e42f41071860d9dc3d3dbf406f715ee0d14dc6dfb8dbec28749ba6a17f5`
- **Lean 4.36.0 Module:** [`lean/MolreaMaskedReactionAttn.lean`](./lean/MolreaMaskedReactionAttn.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies binary reactant mask simplex normalization, exact reaction property delta antisymmetry and path telescoping, and conformer pooling bounds.

- Verified 3 exact-Q masked simplex conservation, reaction delta path telescoping, and convex mean pooling checks
- Formalized 20 Init-only Lean 4.36.0 theorems including reaction_delta_antisymm, reaction_delta_telescoping, and padded_position_zero (ALL_ZERO_BAD)
