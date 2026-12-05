# Average-Case Hardness of Subset Sum in Multiplicative Groups of Units (`arXiv:2611.37908`)

- **Paper:** Alexander Ushakov (Stevens Institute of Technology), *Average-Case Hardness of the Subset Sum Problem in Groups of Units* (`arXiv:2611.37908`).
- **Core Complexity-Theoretic & Lattice-Reduction Results:**
  1. **Universal Subset-Sum Hashing & Leftover Hash Distance (`lem:universal`, `lem:lhl`, `prop:reduction`):**
     Over any finite abelian group $G$ of order $N$, $h_b(x) = \prod_{i=1}^k b_i^{x_i}$ is $1/N$-universal, giving total variation distance bounded via Cauchy–Schwarz:
     $$\mathrm{SD}(\mathcal{P}_{G,k}, \mathcal{U}_{G,k}) \le \frac{1}{2}\sqrt{\frac{N - 1}{2^k}}.$$
     A single call to a planted-$\mathrm{SSP}_{G,k}$ solver ($\delta$ success) solves $\mathrm{GSIS}_{G, k+1, \sqrt{k+1}}$ with probability $\ge \delta - \frac{1}{2}\sqrt{(N-1)/2^k}$ and nonzero relation norm $\|z\|_2^2 = 1 + \sum_{i=1}^k x_i \le k+1$ (at rate $\ge \delta/2$ whenever $2^k \ge N/\delta^2$).
  2. **Squarefree Rank-$d$ Unit Group Family $G_d = U(n_d)$ (`se:groups`, `prop:group-parameters`):**
     Selecting the first $d$ odd primes $p_{d,1} < \dots < p_{d,d}$ in $[d^4, 2d^4]$ with $n_d = \prod_{j=1}^d p_{d,j}$ gives an explicit decomposition $G_d \cong \prod_{j=1}^d C_{p_{d,j}-1}$, quotient $G_d/G_d^2 \cong (\mathbb{Z}/2\mathbb{Z})^d$ confirming $\mathrm{rank}(G_d) = d$, and $(d^4 - 1)^d \le |G_d| \le (2d^4)^d$, bypassing factoring/DLP hardness completely while reducing worst-case $\mathrm{SIVP}_{O(d\ln^{3/2}d)}$ via Gama–Izabachène–Nguyen–Xie (`thm:GINX`).
  3. **Three-Way Complexity Separation (`tab:complexity`, `se:ssp`):**
     Even with prime factorization of $n_d$ provided and fixed $k_d$: worst-case $\mathrm{SSP}$ decision is $\mathrm{NP}$-complete (via $\mathrm{X3C}$), generic decision admits a trivial constant-time YES heuristic (`cor:solvability`), while planted search remains average-case hard under worst-case lattice $\mathrm{SIVP}_\gamma$.
- **Artifacts:**
  - Exact CRT/hashing/norm verifier: `verify_subset_sum_units_lattice_hardness.py`
  - Zero-axiom Lean 4 formalization: `SubsetSumUnitsLatticeHardness.lean`
