# arXiv:2611.39962 — On the Theory of Separation Degrees

- **Author**: Nikolay Bazhenov (Nanyang Technological University)
- **arXiv ID**: `2611.39962` (math.LO)
- **Contribution Directory**: `contributions/2026-12-05_separation_degrees/`
- **Lean Theorems Added**: `20` (cumulative MSI hub total: `8,940`, zero `sorry`, zero warnings, zero `Classical.choice`/`Quot.sound`)

## Core Results Verified
1. **Recursive Isomorphism $\Th(\Lsm) \equiv \TAtwo$ (`thm:main`)**: Proves that the first-order theory of the distributive lattice $\Lsm$ of all Ershov separation degrees (pairs $(A^{[0]}, A^{[1]})$ of disjoint sets under total computable separation reductions $\smle$, with join $\oplus$, meet $\times$, and least degree $\mathbf{0}$) is recursively isomorphic to true second-order arithmetic $\TAtwo = \Th(\mathbb{N}, \mathcal{P}(\mathbb{N}); +, \times, \in)$.
2. **Free Distributive Embedding & Antichain Coding (`lem:cohesiveprime`, `prop:free`, `eq:free`)**: Over a co-c.e.\ $r$-cohesive set $C$, constructs countably many non-zero join-irreducible cuppable degrees $\mathbf{p}_i \in \CP_{\mathbf{a}}[\Lsm]$ generating a free distributive lattice with $\mathbf{0}$, satisfying exact DNF comparison $\mathbf{p}_F \le \bigvee_{G \in \mathcal G} \mathbf{p}_G \iff \exists G \in \mathcal G\;(G \subseteq F)$ and omitting property $\underline{P_i} \not\smle \bigoplus_{j \ne i}\underline{P_j}$.
3. **Trace Lemma & Undirected Graph Coding (`lem:Ja`, `lem:trace`, `prop:fullsets`, `prop:primegraphs`)**: Shows $\CP_{\mathbf{a}}[\Lsm]$ is an at most countable antichain (using computable tag-cut $R$-restrictions, `lem:tagcut`), proves the join-independent pairwise meets $T = \{\mathbf{p}_i \wedge \mathbf{p}_j : i < j\}$ realize every subset $E$ below an upper bound $\mathbf{g} \le \mathbf{a}$ ($\mathbf{p}_i \wedge \mathbf{p}_j \le \mathbf{g} \iff E(i, j)$), and interprets $(\N, \PP(\N); \in)$ modulo $\EqSet_D$.
4. **Parameter Elimination via Lattice Arithmetic Axioms (`def:code`, `prop:standard`)**: Encodes standard arithmetic $(\N;+,\times)$ without parameters via an underlying computable graph (`prop:hodges`) and a first-order lattice formula $\Code(\mathbf{a},\mathbf{b},\mathbf{g})$ expressing unique zero `(C1)`, injective successor `(C2)`, total recursive addition/multiplication `(C3)-(C4)`, and full second-order induction `(C5)`.

## Independent Computational & Formal Audit
- **Zero-Float Exact Verifier (`verify_separation_degrees.py`)**:
  - Audits `tag_cut` restrictions $\underline{A\upharpoonright R}$, parity-split reductions (`lem:tagcut`), and $\Lsm$ join/meet distributivity on finite disjoint pairs.
  - Exhaustively checks Birkhoff free-distributive order equivalence `eq:free` across all $15$ nonempty subsets and antichain families in $\mathrm{FDL}(4)$, verifies join-independence of pairwise meets $T$, and encodes all $2^{10}=1,024$ undirected graphs on $5$ vertices via $x \wedge y \le \mathbf{g}_E$ (`prop:primegraphs`).
  - Audits `Code(a, b, g)` conditions `(C1)-(C5)` and exact powerset surjection `theta(x_V) = V` across all $256$ subsets of $\{0,\dots,7\}$.
- **Constructive Lean 4.36.0 (`SeparationDegrees.lean`)**:
  - 20 constructive theorems covering `tag_cut` disjointness and parity extraction (`lem:tagcut`), distributivity-induced primality (`def:Prm`), cuppable antichain proof (`lem:Ja`), free-meet subset containment, ordered pair uniqueness for graph edges, parameter-free `(C4)-(C5)` arithmetic recursion and induction recovery (`prop:standard`), diagonal bit flipping, and $\EqSet_U$ equivalence laws.
