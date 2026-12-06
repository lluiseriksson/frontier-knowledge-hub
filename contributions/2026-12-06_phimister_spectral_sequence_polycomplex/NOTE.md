# Spectral Sequences of Polycomplexes (`arXiv:2508.14348`, Cycle #1064)

- **Paper:** *The spectral sequence of a polycomplex*, Andrew Phimister (`arXiv:2508.14348`).
- **Core Results:**
  1. **Higher $k$-Complexes:** A $k$-complex $V = \bigoplus_{x \in \mathbb{Z}_{\ge 0}^k} V^{(x_1,\dots,x_k)}$ with commuting-up-to-sign differentials $\partial_i^2 = 0$, $\partial_i \partial_j + \partial_j \partial_i = 0$ ($i \ne j$) forms a total complex $\mathcal{T}(V)^n$ with $\binom{n+k-1}{k-1}$ summands and total differential $d = \sum_{i=1}^k \partial_i$ ($d^{n+1} d^n = 0$).
  2. **$2^k - 2$ Convergent Filtrations:** Every proper nonempty subset $A \subsetneq \{x_1,\dots,x_k\}$ induces a canonically bounded filtration $F_A^s \mathcal{T}(V)^n = \bigoplus_{\sum x_j = n, \sum_{x_i \in A} x_i \ge s} V^{(x_1,\dots,x_k)}$, yielding $\sum_{i=1}^{k-1} \binom{k}{i} = 2^k - 2$ convergent spectral sequences with $E_1^{p,q} = H^q(\mathcal{T}(V[\sum_{x_i \in A} x_i = p]))$.
  3. **Subset Morphisms:** Inclusions $A \subset B$ induce canonical morphisms of spectral sequences $E(A) \to E(B)$.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_phimister_spectral_sequence_polycomplex.py`) + 20-theorem constructive Lean 4.36.0 proof (`PhimisterSpectralSequencePolycomplex.lean`, `0 Classical.choice`, `0 sorry`).
