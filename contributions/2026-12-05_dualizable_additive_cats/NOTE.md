# Dualizable Additive Categories (arXiv:2608.04898)

- **Paper:** Ishan Levy, Jiacheng Liang, Vladimir Sosnilo, *Dualizable additive categories*, arXiv:2608.04898 (`math.KT`, `math.CT`, `math.AT`).
- **Core Results:**
  1. Characterization of dualizable additive $\infty$-categories $\mathrm{Pr}^{\mathrm{add}}_{\mathrm{dbl}}$ as separated Grothendieck prestable categories satisfying $\mathrm{AB4}^*$ and $\mathrm{AB6}$, via Verdier sequences of small additive $\infty$-categories and $(R, I)$-almost mathematics indexed by idempotent ideals $I \subseteq \pi_0 R$.
  2. Categorical equivalence $\mathrm{Ass}^{\mathrm{add}} \simeq \mathrm{Pr}^{\mathrm{add}}_{\mathrm{dbl}}$ sending a dualizable additive category to its compactly assembled subcategory of flat objects $\mathcal{C}^{\mathrm{flat}}$, recovering $\mathcal{C}$ via continuous prestabilization.
  3. Additive rigidity of connective nuclear modules $\mathrm{Nuc}(R)_{\ge 0}$ for connective adic $\mathbb{E}_\infty$-rings $R$ (and uniform Tate rings such as $\mathbb{Q}_p$), identifying them as the additive rigidification of complete modules.
  4. Universal finitary localizing motives $\mathrm{Mot}_{\mathrm{pst}}$ of dualizable additive $\infty$-categories, identification of localizing invariants with spherical sheaves in the $\mathrm{ff}$-topology ($\mathrm{Loc}(\mathrm{Pr}^{\star},\mathcal{E}) \simeq \mathrm{Shv}_{\Sigma}(\mathrm{Pr}^{\star,\mathrm{op}};\mathcal{E})$), and corepresentability of nonconnective algebraic $K$-theory by the unit $\mathcal{U}^{\mathrm{cont}}(\mathrm{Sp}_{\ge 0})$.
- **Verification Scope:**
  - Exact zero-float Python verifier (`verify_dualizable_additive_cats.py`) testing idempotent ideals in finite commutative rings $\mathbb{Z}/m\mathbb{Z}$, $\mathrm{AB6}$ distributivity vs. $M_3$ obstruction, Verdier/K-theory Euler alternation, and spherical $\mathrm{ff}$-sheaf descent.
  - Axiom-free Lean 4.36.0 formalization (`DualizableAdditiveCats.lean`, 20 theorems, zero `sorry`, zero `omega`, zero classical/quotient axioms).
