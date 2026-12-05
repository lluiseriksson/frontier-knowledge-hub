# arXiv:2611.41187 — Zariski Geometry in Topological Fields

- **Authors**: Amador Martin-Pizarro, Martin Ziegler (Albert-Ludwigs-Universitat Freiburg)
- **arXiv ID**: `2611.41187` (math.LO; MSC 2020: `03C45`)
- **Contribution Directory**: `contributions/2026-12-05_zariski_topological_fields/`
- **Lean Theorems Added**: `20` (cumulative MSI hub total: `8,860`, zero `sorry`, zero warnings, zero `Classical.choice`/`Quot.sound`)

## Core Results Verified
1. **Model-Theoretic Local Equivalence (`L:C_vtop_equiv`, `C:loc_equiv_C`)**: Non-discrete V-topological fields are locally axiomatizable in monadic second-order logic (`(K, \FF)` with neighborhood filter $\FF$ at $0$). Taking an $\aleph_1$-saturated local elementary extension makes the topology $\omega$-complete and induced by a valuation; in characteristic $0$, quotienting by the convex subgroup $\Delta = \operatorname{conv}(v(\mathbb N_{>0})) \ne \Gamma$ gives a non-trivial coarsening with residue characteristic $0$, so all non-discrete algebraically closed V-topological fields of the same characteristic are locally equivalent.
2. **General Ritt Theorem (`T:Ritt`)**: For any non-discrete algebraically closed V-topological field $K$ and irreducible affine variety $X \subset K^n$, every non-empty relatively open subset $O \subset X$ is Zariski dense in $X$ (equivalently, every Zariski constructible closed subset of $K^n$ is Zariski closed), proven via local satisfaction, Robinson's model-completeness for $\mathsf{ACVF}$, and Chevalley's valuation extension theorem (`v^*(a_i^* - a_i) > \alpha`).
3. **Uniformity Without Noetherian Ideal Bounds (`P:unif`, `C:unif`)**: Using compactness/ultraproducts of valued fields and \L o\'s's theorem, whether a quantifier-free formula $\varphi(\bar x,\bar b)$ defines a Zariski-closed set is first-order elementary in $\bar b$, yielding uniform bounding polynomials $Q_1,\dots,Q_N$ without invoking non-effective ideal-membership bounds.
4. **Openness of Finite Surjective Projections in All Characteristics (`T:vdW`, `E:not_open`)**: Extending van der Waerden's and Mumford's proof usingcontinuity of roots (`F:PZ`) and a linear-independence separator $R(\bar Y)=\sum d_i(Y_i-b_i)$ over finite conjugate fibers, finite surjective projections $\pi\colon X \twoheadrightarrow K^r$ of irreducible varieties are open in every characteristic.
   - *TeX erratum noted in `E:not_open` (`vtop.total.tex:628`)*: For $X_3^2 X_2 + X_1 X_3 + X_1 + X_2 = 0$, the unique preimage of $(\epsilon, 0)$ ($\epsilon \ne 0$) is $(\epsilon, 0, -1)$ (the manuscript writes $(0, \epsilon, -1)$, which gives $P(0, \epsilon, -1) = 2\epsilon \ne 0$). The geometric separation from $B_1(0,0,1)$ remains valid ($|-1-1|=2>1$).

## Independent Computational & Formal Audit
- **Zero-Float Exact Verifier (`verify_zariski_topological_fields.py`)**:
  - Audits the V-topology axiom $xy \in V \implies x \in U \lor y \in U$ across exact $p$-adic valuations ($p=2,3,5,7$) and Laurent valuations on $\Q(t)$, plus lexicographic convex coarsening $\Gamma/\Delta$ in $\Z\times\Z$.
  - Verifies the exact fibers of `E:not_open`, confirming $(\epsilon, 0, -1)$ is the unique lift over $(\epsilon,0)$ and flagging the $(0,\epsilon,-1)$ typo on line 628.
  - Audits polynomial root-continuity permutations (`F:PZ`), linear conjugate separation $R(\bar Y)$ in $\Q(\sqrt{2},\sqrt{3})$ over $\Q$, and the equivalence between Zariski-open density and closure equality (`R:equiv_notions`).
- **Constructive Lean 4.36.0 (`ZariskiTopologicalFields.lean`)**:
  - 20 constructive theorems covering V-topology pigeonhole over `Nat`/`Int`, lexicographic convex subgroup $\Delta$ and coarsening strictness, all algebraic identities and ball separation of `E:not_open` (including the line 628 coordinate check), positive/negative local-formula invariance, linear separator uniqueness, ultrametric ball closure, root-factor splitting, and general closure monotonicity.
