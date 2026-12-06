# Sourayan Banerjee & Amit Kuber (arXiv:2511.05180) — Model-Theoretic K_1 for Modules over Semisimple Rings

- **Source:** [arXiv:2511.05180](https://arxiv.org/abs/2511.05180) (`main.tex`)
- **Authors:** Sourayan Banerjee, Amit Kuber (IIT Kanpur)
- **Domain:** Model Theory, Algebraic K-Theory & Semisimple Rings

## Core Results

1. **Explicit Model-Theoretic $K_1$ Over Matrix Rings of Division Rings (`K1Final`):**
   Applying Quillen's $S^{-1}S$-construction to definable sets and bijections $\mathcal{C}(M)$ of a right $M_q(R)$-module $M$ (where $R$ is a division ring, $q \ge 1$, and $|M_q(R)| \neq 2$), Banerjee and Kuber prove:
   - $K_1(M_{M_q(R)}) \cong \mathbb{Z}_2$ when $M$ is finite;
   - $K_1(M_{M_q(R)}) \cong \mathbb{Z}_2 \oplus \bigoplus_{i=1}^\infty \left(\frac{R^\times}{[R^\times, R^\times]} \oplus \mathbb{Z}_2\right)$ when $M$ is infinite, correcting earlier errors in [BK] for infinite vector spaces over finite fields $F \neq \mathbb{F}_2$.
2. **Weak Morita Invariance (`K1Morita`):**
   Derives non-functorial weak Morita invariance $K_1(M_{M_q(R)}) \cong K_1(M_R)$, and hence $K_1(R_R) \cong K_1((M_q(R))_{M_q(R)})$ for every division ring $R$ and $q \ge 1$.
3. **Semisimple Product Theorem (`K1semisimple`):**
   Via Wedderburn–Artin $S \cong \prod_{i=1}^k M_{q_i}(R_i)$, when each factor $M_i = M e_i$ is infinite, $K_1(M_S) \cong \prod_{i=1}^k K_1((M_i)_{M_{q_i}(R_i)})$, embedding algebraic $K_1^\oplus(S)$ into model-theoretic $K_1(S_S)$ when each $S_i$ is infinite.

## Verification Summary

- `verify_banerjee_kuber_model_theoretic_k1_semisimple.py`: Exact finite-field matrix group checks over $\mathrm{GL}_q(\mathbb{F}_p)$: verifies Dieudonné / Bass abelianization $\det: \mathrm{GL}_2(\mathbb{F}_p) / [\mathrm{GL}_2(\mathbb{F}_p), \mathrm{GL}_2(\mathbb{F}_p)] \cong \mathbb{F}_p^\times$ by explicitly generating commutators $[A, B]$ to exhaust $\mathrm{SL}_2(\mathbb{F}_p)$ ($p = 3, 5$), exact group cardinalities $|\mathrm{GL}_q(\mathbb{F}_p)| = \prod_{j=0}^{q-1} (p^q - p^j)$, and exception $|M_1(\mathbb{F}_2)| = 2$ vs $|M_q(\mathbb{F}_p)| > 2$.
- `BanerjeeKuberModelTheoreticK1Semisimple.lean`: 20 Lean 4.36.0 theorems formalizing Wedderburn–Artin block dimension sums, weak Morita invariance index matches, finite-field matrix order positivity, and Bass stability shifts (zero bad axioms, zero `omega`).
