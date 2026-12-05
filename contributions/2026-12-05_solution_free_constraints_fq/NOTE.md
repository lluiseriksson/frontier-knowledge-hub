# Asymptotic Independence of Solution-Free Constraints over Finite Fields (`arXiv:2611.40490`)

- **Paper:** Arker Oke Soe (Cornell University) and Victor Souza (University of Cambridge), *Asymptotic independence of solution-free constraints over finite fields* (`arXiv:2611.40490`).
- **Core Additive/Multiplicative Combinatorics Results Formalized:**
  1. **Benjamin's Self-Inverse Density Conjecture & Independence (`thm:density-equation-inverse-fq`, `thm:density-independence-fq`, `thm:counting-equation-inverse-fq`):**
     For non-degenerate linear forms $L, L' \in \mathrm{Lin}_{\ge 3}$ in $\ge 3$ variables over $\mathbb{F}_q$, demanding $A$ is $L$-free and $A^{-1}$ is $L'$-free satisfies $d_{L,L'}(\mathbb{F}_q) = d_L(\mathbb{F}_q) d_{L'}(\mathbb{F}_q) + o(1)$ and self-inverse $d_L^\times(\mathbb{F}_q) = d_L(\mathbb{F}_q)^2 + o(1)$ (proving $d_\Sigma^\times(\mathbb{F}_{p^d}) = 1/9 + o(1)$ as $p \to \infty$ and $\lfloor (p+1)/3 \rfloor^2 / p^2 + o(1)$ as $d \to \infty$), while pair-coupling $\{x, x^{-1}\}$ creates an exact $2$-factor entropy ratio: $\log_2 |\mathcal{F}_L^\times(\mathbb{F}_q)| = (d_L^\times(\mathbb{F}_q)/2 + o(1))q$.
  2. **Simultaneous Sum-Free & Product-Free Asymptotics (`thm:sum-product`, `eq:liminfsup`):**
     Mixed character-sum wrapper intersection establishes $d_{\Sigma,\Pi}(\mathbb{F}_q) = d_\Sigma(\mathbb{F}_q) d_\Pi(\mathbb{F}_q) + o(1)$ with $d_\Pi(\mathbb{F}_q^\times) = d_\Sigma(\mathbb{Z}/(q-1)\mathbb{Z})$, yielding $d_{\Sigma,\Pi}(\mathbb{F}_p) = 1/6 + o(1)$ for odd primes (surpassing the pure sum-product bound $1/5$) and $d_\Pi(\mathbb{F}_{2^d}) \in [1/3, 2/5]$ (attaining $2/5$ whenever $5 \mid (2^d-1)$, e.g. $4 \mid d$).
  3. **Diagonal Power & Mixed Container Independence (`thm:general-independence-fq`, `thm:general-independence-fq-product`):**
     For distinct non-zero powers $r_1,\dots,r_t \in \mathbb{F}_q^\times$ and forms $L_1,\dots,L_t \in \mathrm{Lin}_{\ge 3}$, constraints $A^{r_i}$ $L_i$-free and product-freeness decouple asymptotically into $\prod_i d_{L_i}(\mathbb{F}_q) \cdot d_\Pi(\mathbb{F}_q^\times) + o(1)$.
- **Artifacts:**
  - Exact rational finite-field & discrete-log Green–Ruzsa verifier: `verify_solution_free_constraints_fq.py`
  - Zero-axiom Lean 4 formalization: `SolutionFreeConstraintsFq.lean`
