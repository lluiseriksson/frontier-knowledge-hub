# Cycle #374: Refinements of Bernstein–Kushnirenko Estimate after Philippon & Sombra (`arXiv:2612.05084`)

- **arXiv ID:** `2612.05084` (`math.AG`, `math.CO`)
- **Author:** Pinaki Mondal
- **Contribution ID:** `contributions/2026-12-04_philippon_sombra_bkk`
- **Target Theorem Milestone:** `6,440 / 6,440` cumulative machine-checked Lean 4.36.0 theorems

## Summary of Audited Claims & Exact Verifications

1. **Exact Integer/Rational 2D & 3D Mixed-Volume Polarization & Example `ex:ps:1` / `ex:ps:2`:**
   - Built a pure-stdlib zero-float 2D convex hull + shoelace area and 3D lattice convex-hull facet-volume engine (`six_vol_3d`, exact pyramid signed projection determinants) and exact polarization $\mv_d$.
   - Verified `Example ex:ps:1`: lifted 3D Newton polytopes $(\scrQ_1, \scrQ_2, \scrQ_3)$ yield $\mv_3(\scrQ_1, \scrQ_2, \scrQ_3) = 3$, matching $\mv_2(\np(f_1), \np(f_2)) - M_{2,1,\nu} = 5 - 2 \cdot 1 = 3$ (`Theorem thm:ps:2`) AND exact algebraic elimination over $\mathbb{Q}$ yielding $4 y^3 - 12 y^2 - 15 y - 4 = (2y+1)^2(y-4)$ — exactly `3` solutions in $\mathbb{k}^* \times (\mathbb{k} \setminus \{1\})$ counted with multiplicity (`2` at `(-2, -1/2)` + `1` at `(1, 4)`), and `3` simple roots under generic perturbation.
2. **Lifted vs Toric vs Sylvester Resultant Cross-Checks (`Theorems thm:ps:1, thm:ps:2`, `rem:ps:mv`):**
   - Verified exact agreement between Theorem 1 lifted mixed-volume + boundary term ($\mult_I$) and exact Sylvester resultant isolated-root degree across `6` parametric bivariate families (`4` primitive + `2` non-primitive unique-$(y-1)$-factor systems where `I = {1,2}` contributes cleanly!).
3. **Extended Newton Diagram Intersection & Curve Bundle Formulas (`Prop. prop:ps:np:0`, `ex:ps:22:ps`):**
   - Verified $\np(f_1) = \nd^+_0(f_1) \cap \operatorname{refl}_y(\nd^+_\infty(f_1))$ pointwise over the bounding integer grid (`25` lattice checks) and `10` randomized 3D toric curve-bundle divisor intersection product identities.

## Artifacts & Checks
- Python verifier: [verify_philippon_sombra_bkk.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_philippon_sombra_bkk/verify_philippon_sombra_bkk.py) (`python -W error`, pure stdlib exact `int`/`Fraction`, zero floats)
- JSON certificate: [cert_philippon_sombra_bkk.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_philippon_sombra_bkk/cert_philippon_sombra_bkk.json)
- Lean 4.36.0 proof: [PhilipponSombraBkk.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_philippon_sombra_bkk/PhilipponSombraBkk.lean) (`20` theorems, `lean -DwarningAsError=true`, zero `sorry`, zero warnings, zero `Classical.choice`)
