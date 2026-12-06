# Homology of Epsilon-Strongly Graded Algebras (`arXiv:2507.16778`, Cycle #1081)

- **Paper:** *Homology of Epsilon-Strongly Graded Algebras*, Emmanuel Jerez (`arXiv:2507.16778`).
- **Core Results:**
  1. **Spectral Sequences of Epsilon-Strongly Graded Algebras (Thms. 1 & 2):** For any unital epsilon-strongly $G$-graded algebra $S$ with degree-$1$ component $A = S_1$, constructs convergent spectral sequences $E^2_{p,q} = H_p^{\mathrm{par}}(G, H_q(A, M)) \Rightarrow HH_{p+q}(S, M)$ and cohomological analogues via partial group representations.
  2. **Conjugacy-Class Decomposition (Thm. 3):** Splits the homology spectral sequence into direct summands indexed by conjugacy classes $\overline{g}$ of $G$.
  3. **Globalization & Centralizers (Thm. 4):** Using $\Lambda : K_{\mathrm{par}}G\text{-}\mathrm{Mod} \to KG\text{-}\mathrm{Mod}$, identifies the $\overline{g}$-summand $E^2$-page terms with ordinary group homology of the centralizer $\mathcal{C}_g \le G$, generalizing Lorenz's theorem for strongly graded algebras to Leavitt path algebras, Morita rings, and twisted partial crossed products.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_jerez_epsilon_strongly_graded_homology.py`) + 20-theorem constructive Lean 4.36.0 proof (`JerezEpsilonStronglyGradedHomology.lean`, `0 Classical.choice`, `0 sorry`).
