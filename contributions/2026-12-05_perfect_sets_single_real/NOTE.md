# arXiv:2611.40822 — The Perfect Set Property for Ordinal-Definable Sets in Single-Real Extensions

- **Author**: Jason Zesheng Chen
- **arXiv ID**: `2611.40822` (math.LO)
- **Contribution Directory**: `contributions/2026-12-05_perfect_sets_single_real/`
- **Lean Theorems Added**: `20` (cumulative MSI hub total: `8,900`, zero `sorry`, zero warnings, zero `Classical.choice`/`Quot.sound`)

## Core Results Verified
1. **Positive Consistency via Prikry's Wide-Tree Collapse (`thm:summary(1)`, `lem:prikry`, `thm:wide`)**: Over $L$ ($\kappa = \omega_1^L$), every nonconstructible real in the Prikry wide-tree collapse $\mathbb{W}$ allows building a binary splitting system $(p_s, w_s)_{s \in 2^{<\omega}}$ in $L[G]$ whose branches $h_z = \bigcup_n \stem(p_{z\upharpoonright n})$ remain cofinal in $\kappa$ and thus $\mathbb W$-generic generating all of $L[G]$ (`lem:prikry`). Consequently $z \mapsto \bigcup_n w_{z\upharpoonright n}$ embeds $2^\omega$ into any ordinal-definable $X \not\subseteq L$, yielding $\PK$ inside a single-real extension $L[J(g)]$.
2. **Negative Answer for the L\'evy Collapse (`thm:single-collapse`, `cor:single-od`)**: In $L[g]$ where $g$ is $\Coll(\omega, \omega_1^L)$-generic (or analogously Cohen-generic over $L$, refuting Schilhan's Question 44), the ordinal-definable set of full generators $\{h \in \kappa^\omega : h\text{ is }\mathbb P\text{-generic}, L[h]=L[g]\}$ is uncountable (via $2^\kappa$ pair-swap automorphisms $\rho \circ g$) yet contains no copy of $2^\omega$.
3. **Overlapping Support Construction (`lem:levy-pair`, `lem:levy-replacement`, `eq:levy-overlap`, `eq:levy-cover`)**: Any iterated Cohen branch $y$ through a pruned finitely branching tree $T_x$ fails to recover $x$ (`lem:levy-pair`, else an isolated branch would appear). Using local Boolean completions $\pi_i(a) = \bigwedge\{b \in \mathbb B : a \le i(b)\}$, replacement isomorphisms avoid every lost permanent-decision cylinder $S$ ($U'_j \wedge S = 0$) while covering its lost image $\varphi_j(S) \le W_j$, maintaining $V \le \bigvee_j \varphi_j(A_{j,\alpha})$ across limit stages up to $\kappa$ and forcing disjoint $U_0, U_1$ to overlap on $V$ (`eq:levy-overlap`), contradicting local isomorphism disjointness.
   - *TeX slip noted*: `perfect-sets-in-one-real-extensions.tex:490` writes `"The proof Theorem~\ref{thm:single-collapse}"` (missing `"of"`).

## Independent Computational & Formal Audit
- **Zero-Float Exact Verifier (`verify_perfect_sets_single_real.py`)**:
  - Audits exact Cantor pairing $J$ injectivity and decoding across all `961` pairs `0 <= n, m <= 30` plus pair-swap automorphism orbits (`2^5 = 32` distinct full generators).
  - Audits Boolean completion homomorphisms $i\colon \mathbb{B}_1 \to \mathbb{B}_2$ and $\pi_i(a)$ adjunction identities (`b /\ pi_i(a) > 0 <-> a /\ i(b) > 0`, Galois closure, and disjointness preservation contradicting overlap `eq:levy-overlap`) over finite power-set algebras (`1,000+` checks).
  - Verifies Prikry designated-node homeomorphism $F\colon [q] \to [S]$, binary splitting $w_{s0} \perp w_{s1}$ Cantor injection (`16` leaves), and permanent-decision replacement cover invariance (`eq:levy-cover`).
- **Constructive Lean 4.36.0 (`PerfectSetsSingleReal.lean`)**:
  - 20 constructive theorems covering complete Boolean homomorphism adjunction and overlap contradiction, Cantor binary incompatible-prefix separation, entry-bound ancestor exclusion for permanent-decision chains, replacement-cover preservation (`phi(S) ⊆ W`), Cantor pairing quadratic bijection arithmetic, and wide-tree branching lower bounds.
