# arXiv:2611.41073 — Hamid Lessan's *Models of Arithmetic*

- **Author**: Ali Enayat (University of Gothenburg)
- **arXiv ID**: `2611.41073` (math.LO; MSC 2020: `03C62, 03F30, 03H15, 01A60`)
- **Contribution Directory**: `contributions/2026-12-05_lessan_models_arithmetic/`
- **Lean Theorems Added**: `20` (cumulative MSI hub total: `8,920`, zero `sorry`, zero warnings, zero `Classical.choice`/`Quot.sound`)

## Core Results Verified
1. **Standard Systems & End Extensions (`R_M`, `\SSy_I(M)`)**: Formalizes prime-divisibility coding $X_a^I = \{x \in I : M \models p_x \mid a\}$ and establishes invariance $\SSy(M) = \SSy(N)$ under end extensions $M \subseteq_{\mathrm{e}} N$ of nonstandard models of $I\Delta_0$, together with Lessan's Theorem `5.2.3` showing every initial submodel of $M_2 \models \mathrm{PA}_{\Pi_2}$ satisfying $\mathrm{PA}_{\Pi_2}$ is a countable union or intersection of $\mathrm{PA}$-initial segments.
2. **Local & Bounded Satisfaction (`Lemma 4.1.4`, `\Sat`)**: For $J \preccurlyeq I_\alpha^K$ and $\beta \in J$ small ($E_\gamma(\beta) < \alpha$ for nonstandard $\gamma$), iterated exponentiation $E_0(x)=x, E_{i+1}(x)=2^{E_i(x)}$ bounds Tarski truth-table encodings below $2^{q(\beta+1)^r} < E_m(\beta)$, yielding the uniform relational satisfaction formula $S(\beta, \ulcorner\varphi\urcorner, \langle\bar a\rangle)$ (`Proposition 4.1.5`: recursive saturation of $I_\beta^J$) and the $\Delta_0$-predicate $\Sat(\ulcorner\varphi\urcorner, \langle\bar a\rangle, t)$ for $t > 2^{s^{\mathbb N}}$.
3. **Definable vs Convex Hulls (`definable-hulls`, `prop:lessan-316`, `thm:lessan-428`)**: Contrasts parameter-free definable hulls $K^n(M)\preccurlyeq_{\Sigma_n} M$ (rigid, $I\Sigma_{n-1}+\neg B\Sigma_n$) against their downward convex hulls $I^n(M)\preccurlyeq_{\Sigma_{n-1}} M$ ($B\Sigma_n+\neg I\Sigma_n$, $2^{\aleph_0}$ automorphisms, $\cong$ iff equal $\Th_{\Sigma_n}$ and $\SSy$), alongside strict downward separation $K^n(M)\downarrow K^{n+1}(M)$.
4. **Initial Self-Embeddings & Expandability (`thm:lessan-514`, `Corollary 5.1.5`, `2.3.6`)**: Characterizes proper initial self-embeddability in countable models of $\mathrm{PA}_{\Pi_2}$ via $1$-tallness and $1$-extendability ($I^1(M)=\bigcap\{I\subseteq_{\mathrm{e}} M : I\cong M\}$) and recursive saturation as equivalent to $\mathrm{PA}$-expandability for countable nonstandard Presburger models.
   - *TeX slip noted*: `main.tex:533` writes `"uncounable case"` (`"uncountable case"`).

## Independent Computational & Formal Audit
- **Zero-Float Exact Verifier (`verify_lessan_models_arithmetic.py`)**:
  - Audits prime-divisibility coding $X_a^I$ across all $2^{10}=1,024$ subsets and verifies prefix invariance under end extensions adding higher prime factors.
  - Implements an exact bit-packed Tarski truth-table compiler over $[0, \beta)^r$ for relational arithmetic formulas (graphs of $+, \cdot, <$), checking bit-for-bit agreement with AST evaluation and verifying $2^{q(\beta+1)^r} < E_m(\beta)$ capacity bounds.
  - Audits downward convex hull closure, intersection/union of initial segments, initial-segment rigid fixing on $\mathbb N$, and CRT congruence type realizability for Presburger recursive saturation.
- **Constructive Lean 4.36.0 (`LessanModelsArithmetic.lean`)**:
  - 20 constructive theorems covering iterated exponential tower growth $x < 2^x$, relational graph functionality, end-extension prefix bitmask invariance (`SSy` preservation), downward convex hull idempotence, initial-segment rigidity ($\forall n, j(n)=n$), union/intersection cut closure (`Theorem 5.2.3`), and separation contradiction.
