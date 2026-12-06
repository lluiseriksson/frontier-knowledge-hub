# Computing the $K$-Homology $K$-Theory Product in Splitexact $GK^G$-Theory (`arXiv:2508.03477`, Cycle #1072)

- **Paper:** *Computing the K-homology K-theory product in splitexact algebraic KK-theory*, Bernhard Burgstaller (`arXiv:2508.03477`).
- **Core Results:**
  1. **Closedness of Level-One Products (Thm. 1 / Cor.):** For discrete groups (or inverse semigroups) with very special $G$-actions, the product $L_1 GK^G(A, \mathbf{C}) \otimes_\mathbb{Z} GK^G(\mathbf{C}, B) \to L_1 GK^G(A, B)$ always produces an explicit level-one extended double splitexact sequence diagram $s_+ \nabla_{s_-}$.
  2. **$M_2$-Space Action Criterion (Lem. 1):** An action $\delta$ on $M_2(Z)$ leaves $M_2(J)$ invariant with quotient $\mathrm{id}_{M_2} \otimes \alpha$ iff $J, Z$ are $\delta^{11}$-invariant and $\delta^{21}_g(1_X) - \delta^{11}_g(1_X), \delta^{12}_g(1_X) - \delta^{11}_g(1_X) \in J$.
  3. **Canonical Comparison Functor:** Establishes $\Gamma : GK^G \to kk^G$ linking algebraic splitexact $KK$-theory to Cortiñas–Thom and Ellis half-exact $kk$-theory.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_burgstaller_gk_k_homology_product.py`) + 20-theorem constructive Lean 4.36.0 proof (`BurgstallerGkKHomologyProduct.lean`, `0 Classical.choice`, `0 sorry`).
