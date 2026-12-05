# Hilbert's Tenth Problem Over Quadratic Fields (arXiv:2611.25002)

- **Paper:** *On Hilbert's tenth problem over quadratic fields* (Zhi-Wei Sun, Nanjing University, 2026)
- **Source inspected:** `P105t.tex` (`1-600`)
- **Domain:** Diophantine undecidability, elliptic curves over quadratic fields, $2$-isogeny descent, Shimura covers

## Core Mathematical & Computational Takeaways

1. **Undecidability of $\mathrm{HTP}_{38}(K)$ & 19-Unknown $\mathbb{Z}$ Definition (`Theorem thm:unconditional`, `thm:integers25`):**
   - For $K = \mathbb{Q}(\sqrt{d})$ with $d \in \{2, 3, 6\}$, Hilbert's Tenth Problem in 38 unknowns $\mathrm{HTP}_{38}(K)$ is undecidable, and $\mathbb{Z}$ is Diophantine over $K$ via a 19-unknown integer polynomial $\mathscr{F}_K(x, y_1, \dots, y_{19})$.
   - Builds on OpenAI's negative solution of $\mathrm{HTP}(\mathbb{Q})$ via Shimura-curve seven-contact geometry (`Proposition prop:seven`: $q_* = 367$, $D_* = q_*^2 + 3 = 134692$), normalized cochain descent (`Theorem thm:cochain`), and cyclic elliptic-curve carriers.
2. **Exact Cyclic Carrier $E_a : y^2 = x^3 - a^2 x$ Over $F = \mathbb{Q}(\sqrt{3})$ (`Theorem thm:carrier`, `Lemmas lem:P0`–`lem:dyadic`):**
   - Sets $a = 4 + \sqrt{3}$, $\varepsilon = 2 + \sqrt{3}$ (fundamental totally positive unit of $\mathbb{Z}[\sqrt{3}]$), and $\pi = 1 + \sqrt{3}$ ($\pi^2 = 2\varepsilon$, dividing $2$).
   - **Explicit Nontorsion Point (`Lemma lem:P0`):** $P_0 = (244 + 139\sqrt{3},\, 5334 + 3082\sqrt{3}) \in E_a(F)$ satisfies the exact $\mathbb{Z}[\sqrt{3}]$ identity, while reduction at the split primes above $73$ gives $\#E_a(\mathbb{F}_{73}) = 80$, $\#E_a^\sigma(\mathbb{F}_{73}) = 68$, forcing $\gcd(80, 68) = 4$ and $E_a(L)_{\mathrm{tors}} = E[2]$.
   - **Norm-13 ($a$) Descent (`Lemma lem:thirteen`):** Using $\sqrt{3} \equiv -4 \pmod{(a)}$ and $\varepsilon \equiv 11 \pmod{(a)}$ in $\mathbb{F}_{13}$, squares are $\{1, 3, 4, 9, 10, 12\}$ and fourth powers $\{1, 3, 9\}$, eliminating $\varepsilon$, $-1/\varepsilon^2 \equiv 12$, and $-16 \equiv 10$, giving $\mathrm{rank}\, E_a(F) = 1$.
   - **Dyadic Covering Exhaustion (`Lemma lem:dyadic`):** In the finite quotient ring $R = (\mathbb{Z}/128\mathbb{Z})[X]/(X^2 - 3)$ ($16,384$ elements), the exact sets of squares, fourth powers, and unit fourth powers have sizes **$1368$, $275$, and $256$** respectively, and $(11 + 6X) U^4 + (80 - 32X) V^4$ never equals a square on either unit chart, forcing $\mathrm{rank}\, E_{2a}(F) = 0$ and $\mathrm{rank}\, E_a(L) = 1$.
3. **Routing Relevance (`pc-main`, `msi`):**
   - Complete zero-float finite reproduction of `Lemma lem:dyadic` ($1368$ squares, $275$ fourth powers, $256$ unit fourth powers, exhaustive non-square check in $(\mathbb{Z}/128\mathbb{Z})[X]/(X^2 - 3)$) plus Lean 4 $\mathbb{Z}[\sqrt{3}]$ exact arithmetic for $P_0$, $\pi^2 = 2\varepsilon$, $\varepsilon a = 11 + 6\sqrt{3}$, $16a/\varepsilon = 80 - 32\sqrt{3}$, and $\mathbb{F}_{13}$ fourth-power obstructions.
