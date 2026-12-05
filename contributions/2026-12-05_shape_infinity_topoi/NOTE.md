# arXiv:2608.17525 — Shape Theory of $\infty$-Topoi: Inverse Limits, Products, and (Co)homology

- **Author:** Georg Lehner
- **Domain:** `math.AT` / `math.CT` / `math.GN` ($\infty$-Topoi & Shape Theory)
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Results
- **Functoriality, descent, and homotopy invariance:** $\Pi_\infty: \mathrm{RTop} \to \mathrm{Pro}(\mathrm{An})$ admits a right adjoint $\beta$, preserves colimits and Mayer–Vietoris effective-epimorphism descent, and satisfies $\Pi_\infty(\mathrm{Sh}([0,1]) \times \mathcal{X}) \simeq \Pi_\infty(\mathcal{X})$.
- **Cofiltered limits & Künneth formulas (`Theorems shapeinverselimitspreview`, `Kunnethpreview`):** Preserves cofiltered limits of compact topoi with perfect transition morphisms, and obeys $\Pi_\infty(\mathcal{X} \times \mathcal{Y}) \simeq \Pi_\infty(\mathcal{X}) \triangleright \Pi_\infty(\mathcal{Y})$ (reducing to ordinary $\times$ under pro-compactness or constant shape).
- **Shape determines (co)homology:** Under local contractibility or compactly assembled coefficients $\mathcal{E}$, recovers $H^\bullet(\mathcal{X}, E) \cong E^{\Pi_\infty(\mathcal{X})}$ and $H_\bullet(\mathcal{X}, E) \cong \Pi_\infty(\mathcal{X}) \otimes E$.
