# Non-Archimedean Kuznetsov Formulas & Supercuspidal Selection (arXiv:2611.34689)

- **Paper:** *Non-archimedean generalisations of the Kuznetsov formulas* (Matteo Di Scipio, 2026)
- **Source inspected:** `main.tex` (`1-500`)
- **Domain:** Analytic number theory, automorphic forms on $\mathrm{PGL}_2(\mathbb{Q}_p)$, $p$-adic Bessel transforms

## Core Mathematical & Algorithmic Takeaways

1. **Spectral-Geometric & Geometric-Spectral $p$-Adic Kuznetsov Formulas (`Theorem thm:forward-formula`, `Theorem thm:backward-formula`):**
   - Establishes two companion trace formulas allowing compactly supported $p$-adic test functions $h_p \in \mathcal{S}(\mathrm{PGL}_2(\mathbb{Q}_p)^\wedge)$ (spectral side) or $f_p \in C_c^\infty(\mathbb{Q}_p^\times)$ (geometric side) paired via the representation-theoretic $j$-Bessel kernel $j_{\pi, \psi_p}$ and Euler normalizing constant $\mathcal{L}_\pi(1)$.
   - Unlike Hu–Petrow–Young neighborhood projectors $[\sigma]_{\mathrm{HPY}}$ (size $2$ or $3$ at odd conductor exponents or $p=2$), `Theorem thm:forward-formula` isolates **singletons** $\sigma$, distinguishing twists $\sigma$ and $\sigma \otimes \eta$ whose root numbers satisfy $\varepsilon(1/2, \sigma, \psi) = -\varepsilon(1/2, \sigma \otimes \eta, \psi)$.
2. **Explicit Dihedral Supercuspidal Formal Degrees & Normalization (`Corollary cor:supercuspidal-selection`, `Eq. def:euler-factors`, `Section 2.2`):**
   - For twist-minimal dihedral supercuspidal $\sigma$ of conductor $C(\sigma) = p^{c(\sigma)}$ ($c \ge 9$ if $p = 2$), the formal degree is:
     - $d_\sigma = (p - 1) p^{r - 1}$ when $c(\sigma) = 2r$ (even conductor),
     - $d_\sigma = \frac{p^2 - 1}{2} p^{r - 1}$ when $c(\sigma) = 2r + 1$ (odd conductor, integral for all odd $p$ and divisible by $p^{r-1}$).
   - Euler scaling $\mathcal{L}_\pi(1)$ equals $(1 + p^{-1})^{-1}$ for $c(\pi)=1$ and $1 - p^{-1}$ for $c(\pi) \ge 2$, while congruence level index $\nu(p^c) = p^c (1 + p^{-1}) = p^{c-1}(p+1)$ for $c \ge 1$.
   - Geometric Kloosterman support concentrates on $\mu = c^2 p^k$ with $\gcd(c, p) = 1$, modular inverse $\overline{p}p \equiv 1 \pmod c$, giving square-root cancellation $X^{1/2 + 2\theta}$ in incomplete Kloosterman sums (`Corollary cor:sum-of-kloosterman`) and Dedekind sum equidistribution (`Corollary cor:dedekind`, $e(12\overline{q}S(d,c_0))$).
3. **Routing Relevance (`pc-main`, `msi`):**
   - Exact zero-float integer identities for dihedral formal degrees $d_\sigma$ (even & odd conductor parity), congruence subgroup indices $\nu(p^c) = p^{c-1}(p+1)$, local Euler factor denominators, coprime Kloosterman residue inversion $\overline{p^k}$, and Dedekind-Kloosterman integer denominators $12 S(d, c_0)$.
