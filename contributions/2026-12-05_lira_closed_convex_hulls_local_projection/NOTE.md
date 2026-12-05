# Cycle #572 — Closed Convex Hulls and Local Projection for Linear Integer-Real Arithmetic (`arXiv:2611.37457`)

- **Paper:** *Closed Convex Hulls for Linear Integer-Real Arithmetic*
- **Authors:** Nicolas Koh, Zachary Kincaid (Princeton University, POPL 2027)
- **arXiv ID:** `2611.37457` (`cs.PL`, local source `papers/2611_37457/main.tex` & `local-hull.tex` / `local-projection-supplement.tex` / `convex-hulls.tex`)
- **Domain:** Automated Reasoning / SMT & Program Analysis / Mixed Integer-Real Linear Arithmetic (LIRA)

## 1. Core Constructions & Theorems Audited

1. **Rational-GCD Small-Model Lattice Periodicity (`Lem. lem:small-model-integer-constraints`):**
   - For finite integrality/non-integrality atoms $\bigwedge_{i=1}^{l_1} \mathrm{Int}(c_i z + s_i) \land \bigwedge_{i=l_1+1}^{l_2} \neg\mathrm{Int}(c_i z + s_i)$ with $c_i \in \Q \setminus \{0\}$, sets $D = 1/\gcd(c_1,\dots,c_{l_2})$ and proves exact modular invariance:
     $$m \models F \iff m\bigl[z \mapsto b + ((m(z) - b) \bmod D)\bigr] \models F$$
     with $0 \le (m(z) - b) \bmod D < D$.
2. **Unified Virtual-Term Local Projection for LIRA (`Defs. 1–3`, `Obs. 1`, `Lem. 2–3`):**
   - Combines Loos–Weispfenning LRA model-based projection ($0$ and symbolic $\varepsilon$ virtual terms) and Cooper LIA projection (`d mod D`, bumping to `D` on strict boundary zero remainder) into `selectterm(z, F, m)` and virtual substitution `localproject^z(F, m)`.
   - Over finite-denominator integer-constrained cubes (`Obs. 1`), remainders fall in finitely many rational grid points in $[0, D)$, guaranteeing finite-image convergence.
3. **Closed Convex Hulls & Recession-Cone Equivalence (`Lem. lem:reccone-convhull`, `Sec. 4.1`, `Sec. 6.2`):**
   - Establishes $\mathrm{reccone}(\mathrm{clconv}(\llbracket F \rrbracket)) = \mathrm{reccone}(\llbracket \mathrm{localclosure}(F, m) \rrbracket)$ using rational scalar scaling $\lambda > 1$ making $\lambda r \cdot \vec{c} \in \Z$, checked concretely on Figure 2's polyhedron $G = (8y > -5 \land 5x + 12y \ge 5 \land 19x - 4y \ge -12 \land x - 4y \ge -21) \land \mathrm{Int}(x) \land \mathrm{Int}(y)$ with recession rays $(1, 0)$ and $(4, 1)$ plus LIA rounding example $\frac{3}{2}x + y > 1 \implies 3x + 2y \ge 3$.

## 2. Verification Artifacts

- `verify_lira_closed_convex_hulls_local_projection.py`: Pure-stdlib exact `Fraction` verifier testing rational GCD periodicity (`Lem. 1`), LRA & LIRA virtual-term `selectterm` / substitution (`Abstraction` + `Universality` + `finite-image` residue counts), LIA rounding example `3x + 2y >= 3`, and Figure 2 mixed-cone lattice points + recession-cone stability (`Lem. lem:reccone-convhull`).
- `LiraClosedConvexHullsLocalProjection.lean`: Constructive zero-axiom Lean 4.36.0 formalization (`20` theorems, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
