# Strong Automorphisms of the Differential Field of Transseries (`arXiv:2611.06520`)

- **Paper:** Matthias Aschenbrenner, Lou van den Dries, and Joris van der Hoeven, *The Group of Strong Automorphisms of the Differential Field of Transseries* (`arXiv:2611.06520`).
- **Source inspected:** `auto.tex` (`1-750`)
- **Core Algebraic & Model-Theoretic Results:**
  1. **Internal Semidirect Product Structure (`Theorem A`, `Corollary cor:semidirect product`):**
     Every strongly additive automorphism $\sigma \in \Sigma\mathrm{Aut}_\partial(\mathbb T)$ corresponds uniquely to $(\alpha, c)$ where $\alpha: \mathbb T \to \mathbb R$ is additive and vanishes on the convex hull of $\mathbb R$, and $c \in \mathbb R$, via $\sigma(x) = x + c$ and $\sigma(e^f) = e^{\alpha(f) + \sigma(f)}$. Consequently,
     $$\Sigma\mathrm{Aut}_\partial(\mathbb T) = \mathcal E \rtimes \mathcal T,$$
     splitting into the normal non-abelian **exponential torus** $\mathcal E = \{\sigma : \sigma(x)=x\}$ (`card` $2^{2^{\aleph_0}}$) and non-normal abelian **translation group** $\mathcal T \cong (\mathbb R, +)$.
  2. **Torsion-Freeness, Trivial Center & Definable Closures (`Theorem B`, `Corollaries C, D`):**
     - $\Sigma\mathrm{Aut}_\partial(\mathbb T)$ is torsion-free and has trivial center $Z(\Sigma\mathrm{Aut}_\partial(\mathbb T)) = \{1\}$.
     - Fixed fields show definable closure of $\mathbb R = \mathbb T^{\mathcal T}$, iterated $\exp/\log$ tower Hahn fields, $\mathbb T_{\exp}$, $\mathbb T_{\log}$, and $\mathbb T_{\log}^{\mathbb Q} = \mathbb T^{\mathcal L_\infty}$; furthermore $\{y \in \mathbb T : y y'' = (y')^2\}$ is non-internal to $\mathbb R$.
  3. **Truncation-Closed Hahn Operators & Power-Series Functional Calculus (`sec:prelims`, `prop:6.2`, `cor:P(Phi)`):**
     Every strongly linear contractive endomorphism $\Phi$ ($\Phi(\mathfrak m) \prec \mathfrak m$) makes $(\Phi^n(\mathfrak m))$ summable over every well-based $\mathfrak S$, giving a $C$-algebra homomorphism $P \mapsto P(\Phi) = \sum_{n=0}^\infty c_n \Phi^n$ satisfying $(P+Q)(\Phi)=P(\Phi)+Q(\Phi)$, $(P\cdot Q)(\Phi) = P(\Phi)\circ Q(\Phi)$, and truncation splitting $C[[\mathfrak M]] = C[[\mathfrak M]]_{\succ \mathfrak n} \oplus C\mathfrak n \oplus C[[\mathfrak M]]_{\prec \mathfrak n}$.
- **Artifacts:**
  - Exact rational truncation/semidirect verifier: `verify_transseries_strong_automorphisms.py`
  - Zero-axiom Lean 4 formalization: `TransseriesStrongAutomorphisms.lean`
