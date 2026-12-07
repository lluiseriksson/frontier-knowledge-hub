# Cycle 1411 — Directed Schemes of Ideals & Tukey Reductions

- **arXiv ID**: `2612.07515` (`math.LO`)
- **Authors**: Miguel A. Cardona, Diego A. Mejía, Ismael E. Rivera-Madrid
- **Title**: *Directed schemes of ideals and cardinal characteristics, II: the null additive ideal*

## Key Mathematical Structure
1. **Relational Systems & Tukey Order (`\mathbf{R} \leq_T \mathbf{R}'`)**: Morphisms `(\varphi_-, \varphi_+)` satisfy `\varphi_-(x) \sqsubset' y \implies x \sqsubset \varphi_+(y)`, forming a preorder that preserves additivity/cofinality duality (`\mathfrak{b}`/`\mathfrak{d}`) and commutes with products `\prod_{i \in w} \mathbf{R}_i`.
2. **Directed Schemes of Ideals (`def:ds`, `lem:c0`, `thm:c1`)**: A family `\vec{\mathcal{I}} = (\mathcal{I}_s)_{s \in S}` indexed by a directed preorder `S` with `s \leq s' \implies \mathcal{I}_{s'} \subseteq \mathcal{I}_s` defines `\mathcal{I}^* = \bigcap_{s \in S} \mathcal{I}_s`, yielding `\mathcal{I}^* \leq_T \prod_{s \in D} \mathcal{I}_s` for every cofinal `D \subseteq S` and `\min\mathrm{add}(\vec{\mathcal{I}}) \leq \mathrm{add}(\mathcal{I}^*)`.
3. **Translation-Invariant Additive Ideals (`def:intro-additive`)**: In the Cantor group `2^\omega` under bitwise addition modulo `2`, `\mathcal{I}^A = \{X : X + A \in \mathcal{I} \ \forall A \in \mathcal{I}\}` forms an ideal with `\mathcal{I}^A \subseteq \mathcal{I}` whenever `\mathcal{I}` is translation invariant.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`fractions.Fraction`, pure stdlib, zero float): [verify_directed_ideal_tukey_schemes.py](verify_directed_ideal_tukey_schemes.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [DirectedIdealTukeySchemes.lean](lean/DirectedIdealTukeySchemes.lean)
