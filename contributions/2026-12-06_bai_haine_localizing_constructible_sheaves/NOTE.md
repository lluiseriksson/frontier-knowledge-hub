# Localizing Invariants of Constructible Sheaves (Bai–Haine, `arXiv:2512.12810`)

- **Cycle:** `958`
- **Date:** `2026-12-06`
- **Paper:** *Localizing invariants of constructible sheaves* (`localizing_invariants_of_constructible_sheaves.tex`)
- **Authors:** Qingyuan Bai, Peter J. Haine
- **ArXiv:** `2512.12810` (`math.KT`, `math.AT`, `math.CT`)
- **Primary Lemma:** `bai_haine_localizing_constructible_sheaves`
- **Verification:** `OVH Python (verify_bai_haine_localizing_constructible_sheaves.py, -W error) + Lean 4.36.0 (BaiHaineLocalizingConstructibleSheaves.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Combinatorial Poset-Fiber Splitting (`Theorem intro_thm:splitting_for_functors`):**
   Given a functor $s \colon \mathcal{C} \to P$ from a small $\infty$-category to a poset with fibers $\mathcal{C}_p = s^{-1}(p)$, any continuous localizing invariant $L_{\mathrm{cont}} \colon \mathrm{Pr}^L_{\mathrm{dual}} \to \mathcal{T}$ (in the sense of Efimov) splits canonically via left Kan extensions along $\mathcal{C}_p \hookrightarrow \mathcal{C}$:
   $$L_{\mathrm{cont}}(\mathrm{Fun}(\mathcal{C}, \mathcal{E})) \simeq \bigoplus_{p \in P} L_{\mathrm{cont}}(\mathrm{Fun}(\mathcal{C}_p, \mathcal{E})).$$
2. **Exodromic Stratified Sheaf Decomposition (`Theorem thm:main_theorem_in_intro`, `intro_thm:splitting_for_compact_stalks`):**
   For any exodromic stratified topos $(\mathcal{X}, P)$ and dualizable $\mathcal{E}$, constructible sheaves split cleanly by strata:
   $$L_{\mathrm{cont}}(\mathrm{Cons}_P(\mathcal{X}; \mathcal{E})) \simeq \bigoplus_{p \in P} L_{\mathrm{cont}}(\mathrm{LC}(\mathcal{X}_p; \mathcal{E})) \simeq \bigoplus_{p \in P} L_{\mathrm{cont}}(\mathrm{Fun}(\Pi_\infty(\mathcal{X}_p), \mathcal{E})),$$
   and likewise for compact stalks $L(\mathrm{Cons}_P(\mathcal{X}; \mathcal{E}^\omega))$ when $P$ is finite. The proof reverses open-closed recollements via the extra exodromic adjoints $i_\sharp^c \dashv i^*$ and $j_!^L \dashv j_!$.
3. **Lattice Conjecture Descent to Strata (`Corollary 0.4`):**
   Over $\mathbb{C}$ with finite poset $P$, if each locally constant category $\mathrm{LC}(X_p; \mathrm{Mod}_\mathbb{C})^\omega$ satisfies the lattice conjecture, so does $\mathrm{Cons}_P(X; \mathrm{Mod}_\mathbb{C})^\omega$.
