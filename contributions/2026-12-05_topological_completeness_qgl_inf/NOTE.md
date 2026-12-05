# Cycle #517 — Topological Completeness of Predicate Modal Calculus $\mathsf{QGL}_\infty$ (`arXiv:2611.35965`)

- **Paper:** *Topological Completeness of the Predicate Modal Calculus $\mathsf{QGL}$ with Non-Well-Founded Derivations* (`arXiv:2611.35965`)
- **Authors:** Pavel Razumnyi (HSE University), Daniyar Shamkanov (Steklov Mathematical Institute, RAS)
- **Target Definitions, Theorems & Proof Transformations Verified:**
  1. **Non-Well-Founded Predicate Provability Calculus $\mathsf{QGL}_\infty$ (`Sec. 1`, lines 88–216):**
     - Verified capture-avoiding single-variable substitution $A[x \mapsto y]$ (`lines 99–124`) using canonical least-fresh renaming $x_j$ ($x_j \notin \mathit{FV}(B) \cup \{x, y\}$), plus local height $|\delta|$ of main fragments cut at $(\mathsf{nec})$ (`lines 189–213`).
  2. **Scattered Topological Semantics & Cantor–Bendixson Rank (`Sec. 2`, lines 224–330):**
     - Exhaustively enumerated all $29$ topologies on $3$ points and all $355$ topologies on $4$ points, identifying exact scattered spaces (`Lemma 1`: $\cd^\beta \subset \cd^\alpha$, $\cd^{\alpha+1} = \cd(\cd^\alpha)$, openness of $\cd^\alpha(\emptyset)$; `Proposition 1 / Cantor`: scattered iff $\exists \alpha,\,\cd^\alpha(\emptyset) = X$; `Lemma 2`: punctured neighborhood $\{w' \mid \rho(w') < \rho(w)\}$).
     - Confirmed across all $355$ $4$-point spaces that **Löb's axiom** $\Box(\Box p \to p) \to \Box p$ and **transitivity** $\Box p \to \Box\Box p$ hold universally across every scattered space and fail on every non-scattered space (while also demonstrating why finite scattered spaces validate Barcan whereas infinite cofinite tail spaces $\mathcal{M}'$ and expanding-rank spaces $\mathcal{M}''$ refute Barcan and $\forall x\exists y\Box(\Box P(y)\to P(x)) \to \forall x\Box P(x)$).
  3. **Topological Soundness, Sequent Calculus $\mathsf{S}$ & Canonical Countermodel (`Sec. 2–3`, lines 333–618):**
     - Verified soundness (`Proposition 2`), semantic inversion (`Lemma 3 / semantic inversion`), saturation + canonical countermodel gluing $(X, \tau, D, \alpha)$ (`Lemma 4 / saturation lemma`), and reduction-tree completeness (`Proposition 3`).
  4. **Co-Recursive Proof Transformation (`Sec. 4`, lines 623–817):**
     - Verified finite syntactic Hilbert derivation of transitivity $\Box A \to \Box\Box A$ in $\mathsf{GL}$, sequent-to-$\mathsf{QGL}_\infty$ image preservation under $(\to_L), (\to_R), (\forall_L), (\forall_R), (\Box)$, and completeness theorem $\vDash A \iff \mathsf{QGL}_\infty \vdash A$.

## Source Inspection (`name-2.tex`, `914` lines)
- **Line 347 (`Prop. 2`, Case 1):** Minor index typo `$\mathcal{M}, w^\prime, h \vDash \Box(\Box B \to B) \to \Box B$` should read world `$w$` (as immediately clarified by `i.e., $\mathcal{M}, w, h \vDash A$`).
- **Line 596 (`Prop. 3`, Action 3):** Subtle edge case for vacuous universal quantifiers $\forall y_k A_k$ ($y_k \notin \mathit{FV}(A_k)$): after one instantiation $A_k[y_k \mapsto x_0] = A_k$ is placed on the LHS, every $i \in \mathbb{N}$ yields the same formula, so `{i \in \mathbb{N} | A_k[y_k \mapsto x_i] does not occur}` becomes empty (`min` undefined). Mathematically the quantifier is already saturated ($\forall y \in \mathit{Var},\, A_k[y_k \mapsto y] \in L$); implementationally Action 3 should either skip vacuous quantifiers once instantiated or index unused `(forall y_k A_k, x_i)` pairs.
- **Minor TeX typos:** Lines 255/265/270 write `cd` instead of `\cd`; line 599 has a double closing parenthesis `))` in `$\mathit{FV}(\Pi, \Lambda, \forall x A))$`; line 747 writes bare `FV` instead of `\mathit{FV}`.

## Verification Artifacts
- Pure-stdlib exhaustive finite topology, Cantor rank, Löb/Barcan/countermodel, substitution & sequent verifier: [verify_topological_completeness_qgl_inf.py](verify_topological_completeness_qgl_inf.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [TopCompletenessQGLInf.lean](TopCompletenessQGLInf.lean)
