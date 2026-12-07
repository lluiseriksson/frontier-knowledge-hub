# Sweep #17196 — Curve Stability Conditions (`arXiv:2612.07360`, Cycle #1414)

- **Date:** 2026-12-07
- **Paper:** *Geometric and amply tensored stability conditions on curves*, `arXiv:2612.07360` (`math.AG`)
- **Contribution:** [#16084 — `contributions/2026-12-07_stability_conditions_curves/NOTE.md`](../contributions/2026-12-07_stability_conditions_curves/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-07-17226` | **Lemma ID:** `LEM-2026-12-07-333316773`
- **Verification:** **CLEAN PASS** — verify_stability_conditions_curves.py verified ample-bundle slope decay, HN triangle phase bounds, and P^1 boundary separating <=~ from <~ (SHA-256 `1841cca8d2f9fdb40630d9b1f82ec93b6918a148bb837f96bf7aae06785d9c0a`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Formalized Harder-Narasimhan phase intervals `HNRange`, shift translation width invariance, and symmetric extension envelope bounds (`extUpper_le_bound`, `extLower_ge_bound`).
- Proved Chunyi Li preorder laws (`liWeak_refl`, `liWeak_trans`, `liStrict_implies_weak`, `liStrict_irrefl`) and shift preservation of `Hom = 0` (`homZero_witness_shift`).
- Verified rational Riemann-Roch twist decay and Okada `P^1` phase equality separating `\lessapprox` from `\lesssim` (`prop:con_P1`).
