# Higher Kazhdan Projections, Equivariant Euler Class & Delocalised $\ell^2$-Betti Numbers (`arXiv:2507.20119`, Cycle #1078)

- **Paper:** *Euler characteristics, higher Kazhdan projections and delocalised $\ell^2$-Betti numbers*, Sanaz Pooya, Baiying Ren, and Hang Wang (`arXiv:2507.20119`).
- **Core Results:**
  1. **Baum–Connes Realization (Thm. A):** For a discrete group $G$ with a $G$-finite model $X$ of $\underline{E}G$ and unique nonvanishing higher Kazhdan projection $p_n \in K_0(C^*_{\mathrm{red}}(G))$,
     $$\mu_0^G([\mathrm{Eul}_X^{\mathrm{cmb}}]) = (-1)^n [p_n] = \sum_{\sigma \in G \backslash SX} (-1)^{|\sigma|} [\rho_\sigma].$$
  2. **Bass–Serre Formula for Virtually Free Groups (Cor. B):** For non-amenable finitely generated virtually free $G$ acting on Bass–Serre tree $X$,
     $$-[p_1] = \sum_{v \in \mathrm{vert}\, G\backslash X} [\rho_v] - \sum_{e \in \mathrm{edge}\, G\backslash X} [\rho_e].$$
  3. **Rational Non-Vanishing Delocalised $\ell^2$-Betti Numbers (Cor. C):** For $g \in G$ fixing vertices but no edges of $X$, $\beta_{1,\langle g \rangle}^{(2)}(G) \ne 0$ and lies in $\mathcal{F}_G = \langle \{ 1/|F| : F \le G \text{ finite} \} \rangle \subseteq \mathbb{Q}$.
- **Verification:** Pure stdlib zero-float `fractions.Fraction` Python verifier (`verify_pooya_ren_wang_higher_kazhdan_euler.py`) + 20-theorem constructive Lean 4.36.0 proof (`PooyaRenWangHigherKazhdanEuler.lean`, `0 Classical.choice`, `0 sorry`).
