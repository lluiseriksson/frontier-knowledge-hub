# arXiv:2611.27098 — Idempotent Generically Stable Measures in NIP Groups

- **Paper**: *Idempotent generically stable measures in NIP groups* (Artem Chernikov, 2026).
- **Problem Resolved**: Settles the NIP case of the Idempotent Measure problem (`CGK` Problem 3.41) for arbitrary (not necessarily abelian or solvable) type-definable groups $G$.

## 1. Main Theorem & Proof Architecture

1. **Main Characterization (Theorem 1.1 & Corollary 1.2)**:
   - Let $G$ be a type-definable group in an NIP theory and $\mu \in \mathfrak{M}_G(\mathfrak{C})$ a global generically stable (equivalently fim) Keisler measure. Then $\mu * \mu = \mu$ if and only if $\mu$ concentrates on its type-definable right stabilizer $H := \operatorname{Stab}_{\mathrm{r}}(\mu)$.
   - Whenever idempotent: $H = \operatorname{Stab}_\ell(\mu)$, $\mu^{-1} = \mu$, $\mu$ is the unique left- and right-$H$-invariant global measure on $H$, and $H$ is an `fsg` (finitely satisfiable generics) fim group. Every global generically stable idempotent type is generically transitive.

2. **Sandwich Absorption (Lemma 3.3 & Corollary 3.4)**:
   - Using bounded local weight / averaging (`Fact 2.6`) on $(u, y, v) \mapsto (y, u y v)$ shows $((u, v, y) \mapsto (u y v, y))_*(\mu^{(2)} \otimes \mu) = \mu \otimes \mu$.
   - Fibrewise application (`Lemma 2.5`) yields $\mu * \delta_b * \mu = \mu$ for all $b \models p \in \operatorname{supp}(\mu \res M)$, generalizing inductively to $(w_{m,b})_* \mu^{(m+1)} = \mu$ for $w_{m,b}(x_0, \dots, x_m) = x_0 b x_1 \cdots b x_m$.

3. **Key Overlapping-Product Pushforward (Lemma 3.5)**:
   - Even without commutativity, $F_k(\bar x, \bar y) := (x_{j-1} y_j x_j : 1 \le j \le k)$ and $f_k(\bar x, \bar y) := (F_k(\bar x, \bar y), \bar y)$ push $\mu^{(2k+1)}$ forward to $\mu^{(k)} \otimes \mu^{(k)}$.
   - Proved by induction on $k$ via $r$ overlapping word factorizations $P_{r+1} = P_i y_k S_i$ (`Claim 3.5.1`) and disjoint-block sequential Morley projections (`Claim 3.5.2`), then applying averaging (`Fact 2.6`).

4. **Inversion Symmetry via $G \times G$ Alternating Action & NIP Indiscernibility (Proposition 4.1)**:
   - Under the right $G \times G$-action $t \cdot (u, v) := u^{-1} t v$, setting $c_i = a_{i-1} b_i a_i$, $h_{2j+1} = (c_{2j+1}, b_{2j+1})$, $h_{2j} = (b_{2j}, c_{2j})$, and $Z_i = h_1 \cdots h_i$ produces exact parity alternation:
     $$a_0 \cdot Z_i(e) = \begin{cases} a_i^{-1} & (i \text{ odd}), \\ a_i & (i \text{ even}). \end{cases}$$
   - Disjoint block increments pushforward to $\mu^{(2m)}$, making $(Z_i)_{i \ge 1}$ indiscernible over $M$; Ben Yaacov's NIP Keisler randomization limit (`Fact 2.7`) equates odd terms $\mu(\alpha(x^{-1}))$ and even terms $\mu(\alpha(x))$, proving $\mu = \mu^{-1}$.

5. **Concentration on Stabilizer (Section 5)**:
   - Applying symmetry to both $\mu$ and $\nu := \delta_b * \mu$ (itself idempotent by $\nu * \nu = \delta_b * (\mu * \delta_b * \mu) = \delta_b * \mu = \nu$) gives $\delta_b * \mu = \nu^{-1} = \mu^{-1} * \delta_{b^{-1}} = \mu * \delta_{b^{-1}}$, and convolving on the left by $\mu$ shows $b^{-1}, b \in \operatorname{Stab}_{\mathrm{r}}(\mu)$ for every realization in $\operatorname{supp}(\mu \res M)$.
