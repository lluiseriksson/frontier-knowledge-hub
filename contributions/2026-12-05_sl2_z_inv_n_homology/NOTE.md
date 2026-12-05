# arXiv:2608.25633 — The Integral Homology of $\mathrm{SL}_2(\mathbb{Z}[1/n])$

- **Author:** Isadora Vanzella Picinini
- **Domain:** `math.KT` / `math.GR` / `math.NT`
- **Theorem Count Added:** 20 (Standalone Lean 4.36.0, zero axioms beyond standard core)

## Main Results
Using the diagonal action of $\mathrm{SL}_2(\mathbb{Z}[1/n])$ on the product of Bruhat-Tits trees $\prod_{p \mid n} B_p$ and the Williams-Wisner tree model for $\Gamma_0(n)$:
- **Spectral sequence & rank bounds:** $E^1_{s,t} = \bigoplus_{|S|=s} H_t(\Gamma_0(\prod_{p \in S} p), \mathbb{Z})^{2^{k-s}} \Rightarrow H_{s+t}(\mathrm{SL}_2(\mathbb{Z}[1/n]), \mathbb{Z})$, with closed formula $r(n) = \frac{a(n)}{6} - \frac{2b(n)}{3} - \frac{c(n)}{2} + 1$.
- **Exact $H_3$ rank formula:** When $n = pq$ with $p$ or $q \in \{2,3,5,7,13\}$, $\mathrm{rank}\,H_3(\mathrm{SL}_2(\mathbb{Z}[1/(pq)]),\mathbb{Z}) = r(pq) - 2r(p) - 2r(q) + 1$.
- **Complete abelianization ($H_1$):** $H_1(\mathrm{SL}_2(\mathbb{Z}[1/n]),\mathbb{Z}) \cong 0, \mathbb{Z}/3, \mathbb{Z}/4, \mathbb{Z}/12$ determined solely by $(2 \mid n, 3 \mid n)$.
