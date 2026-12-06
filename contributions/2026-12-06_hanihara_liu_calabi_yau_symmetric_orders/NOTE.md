# Calabi–Yau Structures on Derived and Singularity Categories of Symmetric Orders (Hanihara–Liu, `arXiv:2512.03836`)

- **Cycle:** `973`
- **Date:** `2026-12-06`
- **Paper:** *Calabi--Yau structures on derived and singularity categories of symmetric orders* (`Calabi-Yau_structures_on_derived_and_singularity_categories_of_symmetric_orders.tex`)
- **Authors:** Norihiro Hanihara, Junyang Liu
- **ArXiv:** `2512.03836` (`math.RT`, `math.AG`, `math.CT`)
- **Primary Lemma:** `hanihara_liu_calabi_yau_symmetric_orders`
- **Verification:** `OVH Python (verify_hanihara_liu_calabi_yau_symmetric_orders.py, -W error) + Lean 4.36.0 (HaniharaLiuCalabiYauSymmetricOrders.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **DG Enhancement of Amiot's Serre Functor Connecting Morphism (`Theorem thm:A`):**
   Given an exact sequence of small dg $R$-categories $0 \to \mathcal{B} \xrightarrow{I} \mathcal{A} \xrightarrow{Q} \mathcal{C} \to 0$ with autoequivalence $\nu$ preserving $I\mathcal{B}$, the connecting morphism $\delta \colon H^0(D\mathrm{HH}(\mathcal{B}, M_{\mathcal{B}})) \to H^1(D\mathrm{HH}(\mathcal{C}, M^{\mathcal{C}}))$ lifts Amiot's Verdier-quotient Serre construction to dg enhancements and preserves non-degeneracy when $\mathcal{A} \simeq DD\mathcal{A}$ and $\mathcal{A} \simeq R\mathrm{Hom}_{\mathcal{B}}(\mathcal{A}, \mathcal{A})$.
2. **Right $(d-1)$-Calabi–Yau Structure on $\mathrm{sg}_{dg}\Lambda$ & Cluster Realization (`Theorem thm:B`, `Corollary cor:C`):**
   For a symmetric $R$-order $\Lambda$ over a $d$-dimensional commutative Gorenstein $k$-algebra $R$ with isolated singularities $\mathrm{Sing}_R \Lambda \subseteq \mathrm{Max}^k_d R$, the dg singularity category $\mathrm{sg}_{dg}\Lambda$ admits a genuine right $(d-1)$-Calabi–Yau structure over $k$ (lifting Hanihara–Iyama). If $(R, \mathfrak{m})$ is complete local ($d \ge 2, \mathrm{char}(k)=0$) and $\mathrm{sg}\,\Lambda$ has a $(d-1)$-cluster-tilting object, then $\mathrm{sg}\,\Lambda \simeq \mathcal{C}_\Pi$ for a $d$-dimensional deformed dg preprojective algebra $\Pi$.
3. **Left $d$-Calabi–Yau Structure on Derived Categories (`Theorem thm:left CY structure`):**
   Over a perfect field $k$, $\mathcal{D}^b_{dg}(\mathrm{mod}\,\Lambda)$ (and hence $\mathrm{sg}_{dg}\Lambda$) carries a genuine left $d$-Calabi–Yau structure over $k$, extending Brav–Dyckerhoff to non-commutative symmetric orders.
