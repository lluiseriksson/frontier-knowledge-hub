# Cycle 1408 — Stencil Products of Quivers and Actions of l-Complexes

- **arXiv ID**: `2612.06895` (`math.QA`, `math.CT`, `math.RT`)
- **Author**: Shashank Pratap Singh
- **Title**: *Stencil products of quivers and actions of $\ell$-complexes*

## Key Mathematical Structure
1. **Classification of Unit Stencils (`thm:stencils`, `ex:four`)**: For a fixed stencil quiver `U`, the pushout product `G \otimes_U H` defines a symmetric monoidal category `(\mathsf{Graph}, \otimes_U, U)` if and only if `U` is isomorphic to one of four unit stencils: the initial empty quiver `\varnothing` (disjoint union), the vertex `\bullet` (box product), the single directed arrow `\mathbf{e}` (incidence product), or the single loop `\mathbf{o}` (terminal loop product).
2. **Rigidity & Associativity Obstruction (`prop:unit`, `lem:points`, `prop:assoc`)**: Existence of a unit forces `\mathrm{End}(U) = \{\mathrm{id}_U\}` and unit `U`; associativity on `\bullet` forces `|\mathrm{Hom}(U, G \otimes_U H)| = |\mathrm{Hom}(U, G)| \cdot |\mathrm{Hom}(U, H)|`, collapsing `\mathbf{o} \otimes_U \mathbf{o}_2 \cong \mathbf{o}` whenever `|U_1| \ge 2` (`1 \neq 2^{|U_1|}`), leaving at most one arrow and no isolated vertices.
3. **Closed Structure & Multiplicativity (`lem:pair`, `thm:ihom`)**: Each surviving unit stencil satisfies exact `\mathrm{Hom}` pair bijection (`\mathrm{pair}_{G,H}`), box product obeys the vertex-arrow Leibniz identity `|A(G \otimes_\bullet H)| = |A(G)||V(H)| + |V(G)||A(H)|`, and `(\mathsf{Graph}, \otimes_{\mathbf{e}}, \mathbf{e})` is symmetric monoidal closed with internal Hom `[G, H]` having arrows `\mathrm{Hom}(G, H)` and vertices `\mathrm{Set}(G_1, H_0)`.

## Exact & Lean Verification Artifacts
- Exact Python verifier (`fractions.Fraction`, zero float): [verify_quiver_stencil_products.py](verify_quiver_stencil_products.py)
- Lean 4.36.0 constructive zero-axiom formalization (`20` theorems): [QuiverStencilProducts.lean](lean/QuiverStencilProducts.lean)
