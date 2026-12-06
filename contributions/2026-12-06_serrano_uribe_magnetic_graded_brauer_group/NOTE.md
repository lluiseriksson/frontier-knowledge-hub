# Magnetic Equivariant Graded Brauer Group (Serrano–Uribe, `arXiv:2512.03511`)

- **Cycle:** `974`
- **Date:** `2026-12-06`
- **Paper:** *Magnetic Equivariant Graded Brauer Group* (`Graded_Magnetic_Equivariant_Brauer_group_2026_05_17.tex`)
- **Authors:** Higinio Serrano, Bernardo Uribe
- **ArXiv:** `2512.03511` (`math.KT`, `math.RT`)
- **Primary Lemma:** `serrano_uribe_magnetic_graded_brauer_group`
- **Verification:** `OVH Python (verify_serrano_uribe_magnetic_graded_brauer_group.py, -W error) + Lean 4.36.0 (SerranoUribeMagneticGradedBrauerGroup.lean, 20 theorems, -DwarningAsError=true, 0 omega, 0 bad axioms)`

## Key Theorems
1. **Magnetic Equivariant Graded Brauer Group Structure (`Theorem decomposition GrBr`):**
   For a finite magnetic group $(G, \phi \colon G \to \mathbb{Z}/2)$ encoding linear ($\phi^{-1}(0)$) vs antilinear ($\phi^{-1}(1)$) complex automorphisms of central simple $\mathbb{Z}/2$-graded $\mathbb{C}$-algebras, the similarity classes under $\mathbb{Z}/2$-graded magnetic Morita equivalence form an abelian group explicitly decomposed via twisted 2-cocycle extensions $\rho, \beta$:
   $$\mathrm{GrBr}_{(G, \phi)}(\mathbb{C}) \cong \Bigl( H^2(G, \mathbb{C}^*_\phi) \overset{\bullet}{\times}_\rho \mathrm{Hom}(G, \mathbb{Z}/2) \Bigr) \overset{\bullet}{\times}_\beta \mathbb{Z}/2.$$
2. **Comparison of Split vs Non-Split Magnetic Extensions & Wall–Dyson–Kitaev Classification:**
   Recovers $\mathrm{GrBr}(\mathbb{R}) \cong \mathbb{Z}/8$ and $\mathrm{GrBr}(\mathbb{C}) \cong \mathbb{Z}/2$ alongside Dyson's ten-fold Altland–Zirnbauer scheme, isolating structural differences when $\phi \colon G \twoheadrightarrow \mathbb{Z}/2$ does not split (such as $G = \mathbb{Z}/4 \twoheadrightarrow \mathbb{Z}/2$).
3. **Twisted Magnetic Equivariant $K$-Theory & $4$-Periodicity:**
   Classes in $\mathrm{GrBr}_{(G, \phi)}(\mathbb{C})$ parametrize twistings of magnetic equivariant $K$-theory, explaining both the degree-shift isomorphism and Bott $4$-periodicity for magnetic symmetry sectors.
