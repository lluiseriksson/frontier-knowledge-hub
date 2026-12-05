# Monadic Dependence & Almost Bounded Partition Merge-Width (arXiv:2611.06804)

- **Paper:** *Monadically Dependent Graph Classes Have Almost Bounded Merge-Width* (Jan Dreier, Nikolas Mählmann, Michał Pilipczuk, Szymon Toruńczyk)
- **Source inspected:** `overview.tex` (`1-417`), `main.tex` (`1-60`, `150-330`)
- **Domain:** Finite model theory, structural graph theory, algorithmic metatheorems

## Core Mathematical & Algorithmic Takeaways

1. **Structural Characterization via Partition Merge-Width:**
   - A monadically dependent (NIP) graph class admits, for every radius $r \ge 1$, *almost bounded partition merge-width*: a sequence of vertex partitions starting from discrete singletons ($\mathcal{P}_m$ with $m \le 1 + \log_2 n$) down to $\mathcal{P}_0 = \{V(G)\}$ where each step flips between adjacent parts, splits, and maintains bounded neighborhood intersection at every radius.
2. **Damping & Predamping Halving Invariant `(R1)-(R3)`:**
   - Given threshold $\gamma = \gamma_r$, a pre-partition $\mathcal{Q}_0$ is refined into kept parts $\mathcal{Q}$ plus a damped split-out subset $S$ via three rules:
     - **Rule (R1) (Crossing split):** Any $v$ whose $r$-neighborhood in $H$ intersects $> 9\gamma$ parts of $\mathcal{T}_r(G, Z)$ moves to $S$ (at most $1/9$ of $|A \cup S|$ because average $r$-type size is bounded by neighborhood complexity $|\mathcal{T}_1(G, Z)| \le \gamma_1 |Z|$). After removing at most $2$ flips per vertex type, crossing error stays $\le 18\gamma + 2$.
     - **Rule (R2) (Haussler packing):** Using $\beta$-bounded flip complexity / VC-density, packing threshold $\ell = 9\beta\gamma$ bounds $|Y| \le \beta |X| / \ell \le |A \cup S| / 9$.
     - **Rule (R3) (Online $\varepsilon$-net / Welzl):** Setting $k = 9c\gamma$ bounds the residual hitting set to $\le |A \cup S| / 9$.
   - Summing the three contributions yields $|S| \le \frac{1}{3}|A \cup S|$, i.e., $2|S| \le |A|$ (so $|S| \le |A|/2$), guaranteeing at most $1 + \lfloor \log_2 n \rfloor$ halving rounds.
3. **Radius-$r$ Ball Propagation (`Eq. (2.1)`):**
   - If every $N_H(v)$ intersects at most $m$ parts of $\mathcal{T}_r(G, Z)$, then every radius-$r$ ball $\mathrm{Ball}^r_H[u]$ intersects at most $(m+1)^r$ parts of $\mathcal{T}_1(G, Z)$, lifting $1$-neighborhood sparsity inductively to bounded $r$-balls.
4. **Routing Relevance (`pc-main`, `msi`):**
   - Exact zero-float integer inequalities for Haussler packing, Welzl $\varepsilon$-net halving, $18\gamma + 2$ crossing error, $(m+1)^r$ ball-propagation exponents, and logarithmic partition tree depth (`1 + floor(log2 n)`).
