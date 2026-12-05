# Strong Lyndon Interpolation for Bridge-Free Grammar Logics (`arXiv:2611.16481`)

- **Paper:** Tim S. Lyon (Technische Universität Dresden), *Strong Lyndon Interpolation for Multi-Modal Logics with Converses: A Constructive Approach with Tree Sequents* (`arXiv:2611.16481`).
- **Source inspected:** `main.tex` (`1-148`), `sec-intro.tex` (`1-69`), `sec-interp-calc.tex` (`1-120`)
- **Core Logical & Proof-Theoretic Contributions:**
  1. **Strong Lyndon Interpolation Property (Strong LIP) Separation:**
     Requires an interpolant $I$ for valid $A \to B$ to obey both Lyndon's polarity preservation ($\sigma^+(I) \subseteq \sigma^+(A)\cap\sigma^+(B)$, $\sigma^-(I) \subseteq \sigma^-(A)\cap\sigma^-(B)$) and strong modal-signature confinement ($\sigma^{\mathcal A}(I) \subseteq \sigma^{\mathcal A}(A)\cap\sigma^{\mathcal A}(B)$), properly separating strong LIP from LIP via bridge axioms such as $\langle b\rangle\langle c\rangle A \to \langle a\rangle A$.
  2. **Bridge-Free Grammar Logics + Seriality (`sec:main-theorem`):**
     Every bridge-free grammar logic with converse modalities—including all multi-modal combinations of seriality (`D`), reflexivity (`T`), symmetry (`B`), transitivity (`4`), and Euclideanity (`5`) per converse pair, subsuming $\mathsf{S5}_n$ agent interpolation—constructively enjoys the strong LIP with synthesized correctness proofs $A \to I$ and $I \to B$.
  3. **Tripartite Partition Method & Orthogonal CNF-DNF Duality (`def:interpolant`, `def:orthogonal`, `def:box-interpolant`):**
     - Partitioned sequent labels into left-private $V_1$, right-private $V_2$, and common $V_C$ prevents private relational rules (e.g. `[y]` on `[x]p -> [x]p | [y](q | ~q)`) from leaking alien modal indices into interpolants.
     - Generalized CNF interpolants $\mathcal I = \{\Sigma_1,\dots,\Sigma_n\}$ with orthogonal $\mathcal I^\perp$ satisfy $\emptyset^\perp = \{\emptyset\}$, $\{\emptyset\}^\perp = \emptyset$, Cartesian cardinality $|\mathcal I^\perp| = \prod_{i=1}^n |\Sigma_i|$, polarity swap ($\sigma^+(\mathcal I^\perp) \subseteq \sigma^-(\mathcal I)$, $\sigma^-(\mathcal I^\perp) \subseteq \sigma^+(\mathcal I)$), and box lifting $\langle\!\langle u,w\rangle\!\rangle_x$ collapsing empty disjuncts to $[x]\bot$.
- **Artifacts:**
  - Exact combinatoric & orthogonal-signature verifier: `verify_bridge_free_grammar_strong_lip.py`
  - Zero-axiom Lean 4 formalization: `BridgeFreeGrammarStrongLip.lean`
