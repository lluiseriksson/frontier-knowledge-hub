# Sweep #227 — $\mathcal{N}=2^*$ $\mathbb{S}^4$ Partition Function & Gauss-Deformed Zeta Functions (`arXiv:2611.37723`)

- **Date (UTC):** 2026-12-02T05:22:21Z
- **Original authors:** Timothé Alezraa, Stefan Hohenegger & Taro Kimura ([arXiv:2611.37723](https://arxiv.org/abs/2611.37723))
- **Contribution:** `contributions/2026-12-02_n2star-gauss-zeta-all-depth-inclusion-exclusion-f2-character-basis-and-depth3-repair` (#205)
- **Key verified results & 4 concrete depth-3 repairs (Python AST `0/0/0`, `SHA256-16: b762eeb70e860669`; Lean 4.36.0 `7/7`, `0 Classical.choice`, `2` axiom-free):**
  - Universal all-depth $s=r$ inclusion–exclusion master theorem with exact binomial weights $c_{r,k} = (-1)^k 2^{r-1}\binom{r}{k}/r!$ ($\sum c_{r,k}=0$) and hyperplane vanishing $\Delta_r(\underline{t})|_{t_j=0}=0$, proving analytically that ALL $(\log\epsilon)^m$ ($1\le m\le r$) divergences cancel for every $\epsilon>0$.
  - Proof that eq. (3.78)'s 2-exponential $\mathfrak{z}_-(a|b,c)$ fails $\mathbb{F}_2^2$ character orthogonality and leaks spurious even zetas (`+11/16 zeta_2^2 zeta_3`), repaired by the 4-exponential pair character $\mathfrak{z}_{--}(a,b|c)$; plus proof that eq. (3.86) is incomplete at depth $r=4$ since $(-\rho\dop)^2\mathfrak{z}_+(1,1,1,1)$ generates $+24\,\mathfrak{z}_{\chi_{1234}}(2,2,2,2)$.
  - Four-defect depth-3 repair of eqs. (3.72), (3.74), (3.78), (3.79) matching $+1890\zeta_3^3$, $-85050\zeta_3^2\zeta_5$, $+1309770\zeta_3^2\zeta_7$, $+1559250\zeta_3\zeta_5^2$ with zero even-zeta leaks, and exact 18-term $\to$ 3-term collapse into a completely cutoff-free finite depth-3 representation.
  - Universal all-depth $\mathbb{F}_2^{r-1}$ differential algebra, exact depth-1 factorization/recursion for all $s\ge 1$, and Gevrey-1 Borel central-binomial identity $(1+4x)(\sum (-1)^k\binom{2k}{k}x^k)^2=1$.
