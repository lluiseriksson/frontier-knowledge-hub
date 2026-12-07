# Cycle 1414 — Geometric & Amply Tensored Stability Conditions on Curves

- **arXiv ID**: `2612.07360` (`math.AG`)
- **Author**: Jonas Braun
- **Title**: *Geometric and amply tensored stability conditions on curves*

## Key Mathematical Structure
1. **Slicings & Chunyi Li's Ordering (`defn:slicing`, `defn:relation`, `rmk:1`)**: On a triangulated category `\mathcal{T}`, `\sigma \lesssim \omega` (resp. `\sigma \lessapprox \omega`) holds iff `\phi^+_\omega(E) < \phi_\sigma(E)` (resp. `\leq`) for all `\sigma`-semistable `E`, equivalently `\phi^+_\sigma(E \otimes^L \mathcal{L}^{-n}) \leq \phi_\sigma(E)` under ample twist `\mathcal{L}^n`.
2. **Harder-Narasimhan Orthogonality & Extension Bounds (`lem:zero_phase`, `lemma:P(I)_extension_closed`)**: Whenever `\phi^-(E) > \phi^+(E')`, `\mathrm{Hom}_{\mathcal{T}}(E, E') = 0`, and any distinguished triangle `A \to E \to B` preserves interval phase bounds `\phi^+(E) \leq \max(\phi^+(A), \phi^+(B))` and `\phi^-(E) \geq \min(\phi^-(A), \phi^-(B))`.
3. **Curve Dichotomy vs `\mathbb{P}^1` Separation (`thm:stab`, `thm:main`, `prop:con_P1`)**: On curves of strictly positive genus every `\sigma \in \mathrm{Stab}(C)` is geometric with `\sigma \lessapprox \sigma \otimes^L \mathcal{L}^n` for all `n \geq 1`, whereas on `\mathbb{P}^1` Okada's phase threshold `\phi(\mathcal{O}(-1)[1]) < \phi(\mathcal{O})` yields a non-geometric stability condition satisfying `\sigma \lessapprox \sigma \otimes^L \mathcal{L}` but not `\sigma \lesssim \sigma \otimes^L \mathcal{L}`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`fractions.Fraction`, pure stdlib, zero float): [verify_stability_conditions_curves.py](verify_stability_conditions_curves.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [StabilityConditionsCurves.lean](lean/StabilityConditionsCurves.lean)
