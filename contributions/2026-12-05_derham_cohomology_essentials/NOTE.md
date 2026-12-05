# Cycle #469 — arXiv:2411.06296 (`The Essence of de Rham Cohomology`)

**Author:** Alice Petrov (Mathematical Institute, University of Oxford)
**Source:** [arXiv:2411.06296](https://arxiv.org/abs/2411.06296) (`main.tex`, `sections/*.tex`)

## Key Findings & Independent Verification

1. **Exact Discrete Čech–de Rham / Simplicial Cohomology Verification (Pure $\mathbb{Q}$ Linear Algebra):**
   - Verified $d^{k+1} \circ d^k = 0$ identically and computed exact Betti numbers $b_k = \dim(\ker d^k) - \operatorname{rank}(d^{k-1})$ over $\mathbb{Q}$ (`fractions.Fraction`, zero floats) across:
     - $N$-gon circle $S^1$ ($N \in \{4, 6, 8, 12\}$): $(b_0, b_1) = (1, 1)$, explicit winding cocycle $\int_C \omega_0 = 1 \neq 0$, and exact cocycle vanishing on $C$;
     - Tetrahedral & octahedral triangulations of $S^2$: $(b_0, b_1, b_2) = (1, 0, 1)$, $\chi = 2$;
     - $3 \times 3$ minimal periodic triangulation of $T^2 = S^1 \times S^1$ ($V=9, E=27, F=18$): $(b_0, b_1, b_2) = (1, 2, 1)$, $\chi = 0$;
     - 6-vertex hemi-icosahedral triangulation of $\mathbb{R}P^2$ ($V=6, E=15, F=10$): $(b_0, b_1, b_2) = (1, 0, 0)$ over $\mathbb{Q}$ ($\chi = 1$, confirming loss of $H^n \cong \mathbb{R}$ when orientability fails in Corollary 2.3.1).
2. **Constructive Mayer–Vietoris Short Exact Sequence & Connecting Homomorphism $\delta$ (`thm:2.1`, `sec:proofs/mayer_vietoris`):**
   - Constructed discrete subcomplex cover $(U, V)$ of $6$-cycle $S^1$ (two open $4$-edge arcs intersecting in two disjoint components) and hemisphere cover of $S^2$ ($U \cap V \simeq S^1$): proved exactness $\ker i^k = 0$, $\operatorname{im} i^k = \ker j^k$, $\operatorname{im} j^k = C^k(U \cap V)$ at every degree $k$, Rank-Nullity identity $\sum (-1)^k \dim = 0 \implies \dim H^1(S^1) = 1$, and constructed an explicit rational partition-of-unity lift $(f,g)$ ($f+g=1$) mapping $[c] \in H^0(U \cap V)$ to $\delta[c] \in H^1(S^1)$ with period $1$.
3. **Künneth Convolution, Poincaré Palindrome & Source LaTeX Errata Audit (`sec:1`, `sec:2`, `sec:3`):**
   - Verified Künneth polynomial convolution $P_{M \times N}(t) = P_M(t) P_N(t)$ and $\chi(M \times N) = \chi(M)\chi(N)$ on $S^1 \times S^1$, $S^1 \times S^2$, $S^2 \times S^2$, $T^3$, plus Poincaré duality $b_k = b_{n-k}$ ($\chi = 0$ for odd $n$).
   - Flagged 5 concrete TeX notation/statement errors in `arXiv:2411.06296` verified on disk:
     1. `sections/1-de_rham_cohomology.tex:60`: `\int_C \omega = 0` where `\neq 0` is intended;
     2. `sections/tools/kunneth_formula.tex:14`: `H^0(S^1) = 0` (should be `H^0(S^1) = \mathbb{R}`);
     3. `sections/tools/mayer_vietoris.tex:147`: `\dim H^1(S^1) \cong \mathbb{R}` (conflates dimension `1` with isomorphism `\mathbb{R}`);
     4. `sections/3-de_rham_theorem.tex:99,130,155`: mixes stray index `p` (`H^{p-1}_\Omega`, `p-chains`, `integer p`) with `k`;
     5. `sections/proofs/mayer_vietoris_proof.tex:81,95`: `i^* = j^* is surjective` (should be `j`) and `g\omega` referencing `\sigma`.
