# Accumulation Points, Errata & Cantor–Bendixson Rank of the Group-Theoretical Gauss Function (`arXiv:2611.36760`)

- **Paper:** Alejandro Rey Sanchez, *Accumulation points and small values of the group-theoretical Gauss function* (`arXiv:2611.36760`).
- **Core Group-Theoretic & Topological Breakthroughs:**
  1. **Resolution of Tărnăuceanu's Topological Discreteness Problem (`thm:not-discrete`, `thm:cb-rank`):**
     For $f(G) = \frac{1}{|G|} \sum_{H \le G} |\mathrm{Aut}(H)|$ and $S(G) = \sum_{[H]} |\mathrm{Inj}(H, G)|$,
     $$f(\mathbb{Z}_{2^k} \times \mathbb{Z}_2) = 3 - \frac{1}{2^k} \xrightarrow{k\to\infty} 3 = f(D_{10}), \qquad f(M_{2^n}) = 3 - \frac{1}{2^{n-1}},$$
     proving $3 \in \mathrm{Im}(f) \cap \mathrm{Im}(f)'$: $\mathrm{Im}(f)$ is **not discrete** in $[1, \infty)$ (approached from below by both abelian and nonabelian modular groups).
  2. **Closed-Form $p$-Group Families & Infinite Cantor–Bendixson Rank $\ge \omega$:**
     - Rank-2 abelian $p$-groups (`thm:rank2`): $f(\mathbb{Z}_{p^a} \times \mathbb{Z}_{p^b}) = 1 + \frac{p(p^{2b}-1)}{p+1} - \frac{(p-1)(p^{4b}-1)}{(p^4-1)p^{a+b-1}}$.
     - Arbitrary-rank `thm:elem-ab`: $f(\mathbb{Z}_{p^k} \times \mathbb{Z}_p^r) = 1 + (1 - p^{-k-r}) \sum_{s=1}^r \prod_{j=1}^s (p^{r+1}-p^j)$.
     - Modular nonabelian `thm:modular`: $f(M_{p^n}) = 2p - 1 - \frac{p-1}{p^{n-1}}$ (`f(Z_{p^{n-1}} x Z_p) - f(M_{p^n}) = (p-1)(p-2)` despite isomorphic subgroup lattices).
     - Derived sets `thm:cb-rank`: $\prod_{i=1}^r (p_i^2 - p_i + 1) \in \mathrm{Im}(f)^{(r)} \neq \emptyset$ for all $r \ge 1$ ($\mathrm{CB\text{-}rank}(\overline{\mathrm{Im}(f)}) \ge \omega$).
  3. **Smallest Accumulation Point on Abelian Groups & Errata to [Tar26] (`cor:min-acc-ab`, `sec:errata`):**
     On finite abelian groups, $\mathrm{Im}(f|_{\mathrm{ab}}) \cap [1, 3) = \{1\} \cup \{3 - 2^{-k} : k \ge 1\}$, so $3$ is the unique minimal abelian accumulation point. Corrects four rows of [Tar26] Table 1 ($D_8: 28 \mapsto 7/2$, $D_{12}: 54 \mapsto 9/2$, $A_4: 42 \mapsto 7/2$, $Q_8 \times \mathbb{Z}_2: 334 \mapsto 167/8$) plus $|\mathrm{Aut}(\mathbb{Z}_9 \rtimes \mathbb{Z}_{2^k})| = 27 \cdot 2^k \implies f(\mathbb{Z}_9 \rtimes \mathbb{Z}_{2^k}) = 5$!
- **Artifacts:**
  - Exact rational subgroup-automorphism verifier: `verify_group_gauss_function_accumulation.py`
  - Zero-axiom Lean 4 formalization: `GroupGaussFunctionAccumulation.lean`
