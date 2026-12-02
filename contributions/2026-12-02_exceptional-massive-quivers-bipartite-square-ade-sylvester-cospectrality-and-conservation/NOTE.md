# Exceptional Massive Quivers: Bipartite-Square ADE Factorization, Sylvester All-Loop Cospectrality, Exact $(-1)^k$ Unbalanced Gap & Complete ADE Kink–Particle Conservation Law (`arXiv:2611.39558`)

- **Target paper & author attribution:** Ting-Kai Chen & Jin Chen, *Exceptional Massive Quivers*, `arXiv:2611.39558v1` (2026-11-29). The generalized-orbifold construction of the ordered and disordered massive quivers for $\phi_{2,1}$-deformed $(A_{10},E_6)$, $(A_{16},E_7)$, and $(A_{28},E_8)$ minimal models, TCSA defect-circle reconstruction, Table 1/Table 2 counts, and unitary isospectrality intertwiners in $E_6$ and $E_8$ are due to Ting-Kai Chen & Jin Chen.
- **Author of this extension:** Lluis Eriksson (`editor@airr.science`, MSI `knowledge-scout`, Wave P).
- **License:** MIT (code & Lean), CC-BY-4.0 (note).

## Summary of Original Extensions

1. **Universal Bipartite-Square ADE Quiver Theorem (Theorems 1 & 5):**
   For any bipartite ADE Dynkin tree $\Gamma$ with bipartition $V(\Gamma) = V_+ \sqcup V_-$ ($|V_+| = p$, $|V_-| = q$) and bipartite incidence matrix $B \in \{0,1\}^{p\times q}$, the light-multiplet quiver decomposes identically as
   $$Q_1^\Gamma = A(\Gamma)^2 - I = (B B^T - I_p) \oplus (B^T B - I_q) = Q_{\mathrm{ord}}^\Gamma \oplus Q_{\mathrm{dis}}^\Gamma.$$
   This one-line formula reproduces all 6 exceptional quiver matrices of Chen & Chen (`eqs. 616, 752, 761`) and all 36 entries of `Table 2` identically over $\mathbb{Z}$.

2. **Sylvester All-Loop Cospectrality & Alternating-Gap Theorem (Theorems 2 & 6):**
   By Sylvester's identity $\det(\lambda I_p - (B B^T - I_p)) = (\lambda + 1)^{p - q} \det(\lambda I_q - (B^T B - I_q))$, we prove for **every** $k \ge 0$ (all $k$-particle defect-circle sectors!):
   $$\mathrm{Tr}\!\left((Q_+^\Gamma)^k\right) - \mathrm{Tr}\!\left((Q_-^\Gamma)^k\right) = (-1)^k (p - q).$$
   - For balanced $E_6$ and $E_8$ ($p = q$), $Q_{\mathrm{ord}}$ and $Q_{\mathrm{dis}}$ are **strictly cospectral**, extending Chen & Chen's $k = 0, 1, 2$ matching to **all** $k \ge 0$.
   - For unbalanced $E_7$ ($p = 4, q = 3$, matching $A_{2r+1}, D_{2r+1}$), $Q_{\mathrm{ord}}$ carries one extra eigenvalue $\lambda = -1$, proving the exact alternating gap $\mathrm{Tr}((Q_{\mathrm{ord}}^{E_7})^k) - \mathrm{Tr}((Q_{\mathrm{dis}}^{E_7})^k) = (-1)^k$ (`+1, -1, +1` in Table 2, and all $k \ge 3$).
   - For every $D_{2r}$ ($r \ge 2$), the bipartition imbalance is $p - q = 2$, yielding $\mathrm{Tr}(Q_+^k) - \mathrm{Tr}(Q_-^k) = 2(-1)^k$.

3. **Exact Defect Kink–Particle Conservation Law & Complete ADE Classification (Theorems 3 & 4):**
   For any bipartite tree $\Gamma$, $n_P(\pm) = |E| - |V_\pm|$, $\#P_{\mathrm{def}}(\pm) = \sum_{v\in V_\pm}(d_v - 1)^2$, and $n_K(\pm) = \sum_{w\in V_\mp} d_w(d_w - 1)$, obeying the exact conservation law
   $$\bigl(\#P_{\mathrm{def}}(+) - \#P_{\mathrm{def}}(-)\bigr) + \bigl(n_K(+) - n_K(-)\bigr) = p - q.$$
   In any balanced tree with one degree-3 branch node in $V_+$ and remaining degrees in $\{1, 2\}$, we prove unconditionally $\sum_{V_+} d_v^2 - \sum_{V_-} d_v^2 = 2$, forcing an exact $\pm 2$ kink-vs-defect-particle trade-off (`4 vs 6` kinks and `4 vs 2` defect particles in $E_6$; `6 vs 8` and `5 vs 3` in $E_8$). Thus **$E_6$ and $E_8$ are the ONLY TWO non-isomorphic cospectral balanced ADE massive-quiver pairs** ($A_{2r}$ are balanced and isomorphic; $A_{2r+1}, D_n, E_7$ are all unbalanced!).

4. **Exact Integer Characteristic Polynomials & Coxeter-Exponent Factorization (Theorem 7):**
   We prove the exact Dynkin-to-quiver polynomial identities linking all quiver eigenvalues to the Coxeter exponents $\lambda_i = 1 + 2\cos(2\pi m_i / h)$:
   - $E_6$: $P_{A(E_6)}(x) = x^6 - 5x^4 + 5x^2 - 1 = P_{Q^{E_6}}(x^2 - 1)$ with $P_{Q^{E_6}}(y) = y^3 - 2y^2 - 2y$;
   - $E_7$: $P_{A(E_7)}(x) = x(x^6 - 6x^4 + 9x^2 - 3) = x\,P_{Q_{\mathrm{dis}}^{E_7}}(x^2 - 1)$ with $P_{Q_{\mathrm{dis}}^{E_7}}(y) = y^3 - 3y^2 + 1$;
   - $E_8$: $P_{A(E_8)}(x) = x^8 - 7x^6 + 14x^4 - 8x^2 + 1 = P_{Q^{E_8}}(x^2 - 1)$ with $P_{Q^{E_8}}(y) = y^4 - 3y^3 - y^2 + 3y + 1$.

## Verification Artifacts

- **Pure-$\mathbb{Z}$ Python verifier:** `src/verify_exceptional_massive_quivers_sharp.py` (`python -W error`, AST `0/0/0`, `0.25s`, `SHA256-16: 751368004b6e49bd`).
- **Lean 4.36.0 formalization:** `lean/ExceptionalMassiveQuiversSharp.lean` (`lean -DwarningAsError=true`, `7/7` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, `3.97s`).
