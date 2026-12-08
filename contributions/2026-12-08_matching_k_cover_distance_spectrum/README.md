# Distance Spectral Radii for Matching-$k$-Covers in Graphs & Bipartite Graphs (`arXiv:2612.10618`)

- **Paper:** *Distance spectral radii for the existence of matching-$k$-covers in graphs and bipartite graphs* — Sizhong Zhou, Qiuxiang Bian, Hongxia Liu (`math.CO`).
- **Core results verified:**
  1. **General connected graph threshold (`Theorem 1.2`):** For $k \ge 2$ and connected $G$ of order $n \ge k+2$, extremal distance spectral radii of $K_1 \vee ((k+1)K_1 \cup K_{n-k-2})$ (and $K_2 \vee 5K_1$ at $(k,n)=(2,7)$, $K_2 \vee 7K_1$ at $(k,n)=(3,9)$) bound matching-$k$-covers via exact fractional-part / integer-matrix characteristic polynomials $\det(\lambda I - M_\pi)$ of equitable partitions (`Lemma 2.4`).
  2. **Balanced bipartite threshold (`Theorem 1.4`):** For $k \ge 1$ and $n \ge k+2$, $K_{k+1,1}\nabla K_{n-k-1,n-1}$ gives the exact extremal distance spectral threshold for balanced bipartite matching-$k$-covers.
  3. **Ait Ferhat et al. Tutte/Hall criterion & Wiener index bound (`Lemma 2.1`, `Lemma 2.3`):** $G$ has a matching-$k$-cover ($k \ge 2$) iff $|S| \le k |N_G(S)|$ for every independent set $S$, with distance Rayleigh quotient $\mu(G) \ge 2 W(G) / n$.
- **Artifacts:**
  - Exact rational quotient-polynomial, Wiener-index & matching-$k$-cover verifier: [verify_matching_k_cover_distance_spectrum.py](./verify_matching_k_cover_distance_spectrum.py)
  - Constructive `Init`-only Lean 4.36.0 proofs (20 theorems): [MatchingKCoverDistanceSpectrum.lean](./lean/MatchingKCoverDistanceSpectrum.lean)
