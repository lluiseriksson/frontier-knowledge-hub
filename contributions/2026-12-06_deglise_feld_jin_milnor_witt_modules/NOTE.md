# Homological Milnor–Witt Modules and Chow–Witt Groups over General Bases (Déglise–Feld–Jin, `arXiv:2512.09876`)

- **Cycle:** `965`
- **Date:** `2026-12-06`
- **Paper:** *Homological Milnor-Witt modules and Chow-Witt groups over general bases* (`MWhomod-arXiv.tex`)
- **Authors:** Frédéric Déglise, Niels Feld, Fangzhou Jin
- **ArXiv:** `2512.09876` (`math.AG`, `math.AT`, `math.KT`)
- **Primary Lemma:** `deglise_feld_jin_milnor_witt_modules`
- **Verification:** `OVH Python (verify_deglise_feld_jin_milnor_witt_modules.py, -W error) + Lean 4.36.0 (DegliseFeldJinMilnorWittModules.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Results
1. **Homological & Cohomological Milnor–Witt Cycle Modules with Pinnings (`Definition df:homcycmod`, `thm:eqpin`):**
   Extends Rost's cycle modules and Feld's field-level Milnor–Witt modules to any excellent base scheme $S$ equipped with a dimension function (without assuming a base field or $2 \in \mathcal{O}_S^\times$), establishing proper pushforwards, smooth pullbacks, lci Gysin maps, $\mathrm{SL}$-orientation via Thom/Euler classes, and cdh/hyperenvelope descent. Pinnings induced by a dualizing complex give a purity duality equivalence between homological MW-homodules and cohomological MW-modules.
2. **Singular Borel–Moore Chow–Witt Groups & Canonical Duality (`prop:duality-CHW`):**
   Defines Borel–Moore Chow–Witt groups $\widetilde{\mathrm{CH}}_p(X/S, \mathcal{L})$ for possibly singular and mixed-characteristic schemes satisfying localization sequences, $\mathbb{A}^1$-homotopy invariance, and canonical duality:
   $$\widetilde{\mathrm{CH}}_p(X/S, \mathcal{L}) \simeq \widetilde{\mathrm{CH}}^{d-p}(X, \omega_{X/S} \otimes \mathcal{L}^\vee) \qquad (d = \dim(X/S)).$$
3. **Generalized Bloch Formula, Representability & Chow Comparison (`thm:Bloch-formulas`, `thm:PicW=PicR`):**
   Over regular $S$ of dimension $\le 1$, proves generalized Bloch formulas identifying $\widetilde{\mathrm{CH}}$ with unramified Milnor–Witt cohomology (yielding representability in $\mathrm{SH}(S)$), and analyzes the forgetful comparison $F \colon \widetilde{\mathrm{CH}}_p(X/S, \mathcal{L}) \to \mathrm{CH}_p(X)$ in mixed characteristic.
