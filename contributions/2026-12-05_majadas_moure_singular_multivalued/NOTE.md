# Vanishing of Singular Multivalued Homology on Compact Hausdorff Spaces (arXiv:2605.12585)

- **Author:** Alejandro O. Majadas-Moure (Universidade de Santiago de Compostela), *Singular multivalued homology*, arXiv:2605.12585 (`math.AT`, `math.KT`).
- **Core Results:**
  1. **Topological Correspondence Translation (`Definition` & `Lemma lema composicion`):** Translates algebraic Suslin correspondences into continuous multivalued maps $T \subset X \times Y$ whose first projection $\tau|_T : T \to X$ is proper, surjective, and finite-fibered; proves closure under associative correspondence composition $S \circ R \in M(X, Z)$ and constructs singular multivalued homology $H_n^M(X)$ and homotopy groups using simplices $\sigma : \Delta_n \rightrightarrows X$.
  2. **Universal Vanishing for Compact Hausdorff Spaces (`Theorem teor principal`):** Proves that for **every** compact Hausdorff space $X$ and **every** $n > 0$, $H_n^M(X) = 0$ (and multivalued homotopy groups vanish for $n > 0$), generalizing the degree-$1$ vanishing theorem to all higher degrees and yielding multivalued Lefschetz fixed-point applications.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_majadas_moure_singular_multivalued.py`) testing associative correspondence relation composition $S \circ R \subset X \times Z$ on finite Hausdorff discrete sets with finite surjective fibers, proper-projection graph pullback checks, and simplex barycentric correspondence chain complex exactness $\partial^2 = 0$ & contracting chain-homotopy $h \partial + \partial h = \mathrm{id}$ for $n > 0$.
  - Axiom-free Lean 4.36.0 formalization (`MajadasMoureSingularMultivalued.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
