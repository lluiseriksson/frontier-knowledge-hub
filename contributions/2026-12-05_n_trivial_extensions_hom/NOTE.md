# Homological Aspects of `n`-Trivial Extensions of Rings (arXiv:2609.00855)

- **Author:** Lixin Mao (Nanjing Institute of Technology)
- **Core Results:**
  - **Module Category Equivalences (`Proposition prop: 2.3`, `prop: 2.4`):** Shows `(R ltimes_n M)-Mod` (`R ltimes_n M = bigoplus_{i=0}^n M^{otimes i}`) is equivalent to both the tensor-shift category `Omega` and the hom-shift category `Upsilon`, with four adjoint functors `(T, U)`, `(U, H)`, `(C, Z)`, `(Z, K)` satisfying `C T = id`, `U Z = id`, `K H = id`.
  - **Characterization of Projective, Injective, Flat & Finitely Generated Modules (`Theorems thm: 2.8, 2.9, 2.10, 2.12`):** Characterizes projective `(X, f) ~= T(P)` via exactness of `M^{n+1} otimes X -> M otimes X -> X` and `coker(f)` projective, alongside dual characterizations for injective/flat modules via `H(E)`.
  - **Ring-Theoretic & Homological Formulas (`Theorems 3.1-3.4, 4.2-4.9`):** Classifies when `R ltimes_n M` is left perfect, Noetherian, coherent, Artinian, hereditary, self-injective, or Kasch, and gives homological dimension bounds (`pd`, `id`, `fd`).
- **Verification:** `verify_n_trivial_extensions_hom.py` + `NTrivialExtensionsHom.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).