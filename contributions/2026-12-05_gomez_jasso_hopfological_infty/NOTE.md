# Hopfological Algebra, Revisited in Stable $\infty$-Categories (arXiv:2606.19485)

- **Authors:** Juan Omar Gómez (Bielefeld), Gustavo Jasso (Köln), Marius Nielsen (NTNU), *Hopfological algebra, revisited*, arXiv:2606.19485 (`math.RT`, `math.CT`, `math.KT`).
- **Core Results:**
  1. **Internal Monoidal $\infty$-Categorical Definition (`Definition def:Hopfological_derived_category`):** Recasts Khovanov–Qi's Hopfological derived category of a left $H$-module algebra $A$ over a finite-dimensional Hopf algebra $H$ intrinsically as $\mathcal{D}(A, H) := \mathrm{LMod}_A[\mathrm{StMod}_H]$ inside the rigidly-compactly generated symmetric monoidal stable $\infty$-category $\mathrm{StMod}_H$, naturally generalizing Hopfological algebra to any rigidly-compactly generated symmetric monoidal stable $\infty$-category and linking to Holm–Jørgensen's $Q$-shaped derived categories.
  2. **Tensor Splitting, Derived Morita Invariance & Lifted Krause Recollement (`Theorems A, B, C`):**
     - Proves a Lurie relative tensor splitting $\mathcal{D}(A,H) \simeq \mathcal{D}(\mathrm{LMod}_A) \otimes_{\mathcal{D}(\mathrm{Mod}_{\mathbf{k}})} \mathrm{StMod}_H$ whenever $H$ acts trivially on $A$.
     - Deduces nontrivial derived Morita invariance for $H$-trivial algebras from bimodule equivalences $X \otimes^{\mathbb{L}}_A -$.
     - Lifts Krause's classical recollement $\mathrm{StMod}_H \hookrightarrow \mathrm{K}(\mathrm{Inj}_H) \rightleftarrows \mathcal{D}(\mathrm{LMod}_H)$ to a commutative ladder of recollements relating $\mathcal{D}(A,H)$, $\mathrm{LMod}_A[\mathrm{K}(\mathrm{Inj}_H)]$, and $\mathcal{D}(\mathrm{LMod}_{A\# H})$.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_gomez_jasso_hopfological_infty.py`) checking $p$-DG nilpotency ($\partial^p = 0$ on $\mathbf{k}[\partial]/(\partial^p)$), smash-product $A \# H$ module action compatibility, projective/stable quotient Grothendieck ring $K_0(\mathrm{stmod}_H) = K_0(\mathrm{mod}_H)/\langle [H] \rangle$, and Krause recollement orthogonality (`im(i_*) == ker(j^*)`).
  - Axiom-free Lean 4.36.0 formalization (`GomezJassoHopfologicalInfty.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
