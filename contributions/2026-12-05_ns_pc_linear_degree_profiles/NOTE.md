# Uniform NS & PC Linear Degree Lower Bounds (arXiv:2611.07280)

- **Paper:** *Degree profiles of uniform polynomial consequences: Linear lower bounds for Nullstellensatz and Polynomial Calculus* (Søren Riis, 2026)
- **Source inspected:** `main.tex` (`1-600`)
- **Domain:** Algebraic proof complexity (Nullstellensatz / Polynomial Calculus), representation stability ($\mathbb{F}_p[S_n]$), $p$-adic spectra

## Core Mathematical & Proof-Complexity Takeaways

1. **Optimal Linear Lower Bounds & Four-Way Classification (`Sections 1`, lines `37-62`, `415-482`):**
   - Strengthens the LICS 2008/2009 $\Omega(\log n)$ NS and $\Omega(\log\log n)$ PC bounds to asymptotically optimal **$\Omega(n)$ linear degree lower bounds** for uniform polynomial consequences over fields of positive characteristic $p > 0$ (settling Riis's 2008/2009 conjecture, matching $\Theta(n)$ injective-map examples and $\Theta(n)$ peaks).
   - Every uniform consequence problem falls into four mutually exclusive, exhaustive patterns $\mathrm{T}_1$–$\mathrm{T}_4$ (captured topologically by a $p$-adic hardness spectrum: empty, full space, nonempty proper clopen, closed non-open), separating polynomial vs exponential size under explicit dense coefficient lists:
     - $\mathrm{T}_1$: bounded degree ($O(1)$),
     - $\mathrm{T}_2$: linear lower bound $\Omega(n)$ (no recurring finite degree),
     - $\mathrm{T}_3$: periodic mixture (constant degree on proper residue subset, $\Omega(n)$ on complementary residues),
     - $\mathrm{T}_4$: infinitely many recurring finite degrees with finite $\Omega(n)$ peaks and bounded $\liminf$.
2. **Linear Support Budget, Onset & Prime-Power Period (`Section 1`, lines `453-513`):**
   - For variable support $\le k$, axiom index support $\le s$, and target index support $\le t$, the conservative pairing support budget is $R(d) = 2kd + s + t$.
   - Degree-$d$ derivability is periodic above linear onset $n > 2 R(d)$ with period $q = p^a$ chosen as the least prime power exceeding $R(d)$, lifting $\Gamma_n \vdash_{\mathrm{S}, \le d} G^{(n)}$ along $\Gamma_{n + \ell q} \vdash_{\mathrm{S}, \le d} G^{(n + \ell q)}$.
   - Reuses one retained label pool bounded linearly by $\max_{b \le R(d)} (2b - 1)$ instead of fresh per-length $\Omega(b^2)$ allocations, paired with exact nilpotent deletion functors $\ker z / (\ker z \cap \operatorname{im} z)$.
3. **Routing Relevance (`pc-main`, `msi`):**
   - Exact zero-float integer bounds on support budgets $R(d) = 2kd + s + t$, linear onset $n > 2R(d)$, prime-power period $q = p^a \in (R(d), p R(d)]$, retained pool peak $2R(d) - 1$, NS–PC inequality $h_{\mathrm{PC}}(n) \le h_{\mathrm{NS}}(n)$, and finite-field $p$-nilpotent shift orbits.
