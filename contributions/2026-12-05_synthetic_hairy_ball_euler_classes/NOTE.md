# Cycle #560 — Vector Fields on Spheres and Euler Classes (Synthetic HoTT & Audit)

- **arXiv:** [`2611.36682`](https://arxiv.org/abs/2611.36682) ([math.AT] / [math.LO] / [math.CT])
- **Authors:** Ulrik Buchholtz (Nottingham), J. Daniel Christensen (Western), David Jaz Myers (Topos Institute)
- **Domain:** Synthetic Homotopy Theory / Type Theory / Vector Fields & Euler Classes / Formalization Audit
- **Slug:** `synthetic_hairy_ball_euler_classes`

## Paper Summary & Formalization Audit Findings

Buchholtz, Christensen, and Myers develop sphere bundles, Euler classes ($\mathrm{K}(\mathbb{Z}, n) \simeq \mathrm{BAut}_1(\mathrm{K}(\mathbb{Z}, n-1))$), the Thom isomorphism without an a priori Thom class, join-power orthogonal complement bundles ($\theta^n(x) : A \star \tau^n(x) \simeq E^{\star n}$), tangent bundles of $S^n$, $\mathbb{R}P^n$, and $\mathbb{C}P^n$, odd-sphere vector-field sections, and synthetic Euler class computation $1 + (-1)^{n+1}$ giving the Hairy Ball Theorem:

1. **Formalization Coverage & Gap Audit (`Sec. 1.1`, `Reflections.v`, `Spheres.v`):**
   - Verified the exact boundary between formalized Coq/Rocq-HoTT results (`CoHSpace.v`, `Euler.v`, `Conn.v`, `ThomEuler.v`, `TorsorTangent.v`, `Spheres.v`, `ProjectiveSpaces.v` in `jarlg/central-types`) and explicitly unformalized (`\notform` / admitted) parts recorded in the LaTeX source (`tangent2.tex`):
     - `\notform` unformalized theorems: `Cor. hairy-ball-theorem` (`ll. 2431`), $\mathbb{R}P^n$ non-section corollary (`ll. 2449`), `Thm. tau-sphere-oriented` (`ll. 2639`), `Prop. euler-alpha` (`ll. 2738`), `Prop. euler-degree` (`ll. 2795`), and `Thm. euler-class-sphere` (`ll. 2809`).
     - Admitted lemma (`ll. 318, 1957`): the **pentagon identity for the join** (`\assoc`) in `Prop. reflection-join-reflections` (`Reflections.v`), which underpins $\mathbb{C}P^n$ reflection/tangent bundles.
2. **Simplicial Join Calculus & Pentagon Coherence (`Lem. JoinAssoc`, `Thm. euler-class-sphere`):**
   - Constructed exact combinatorial cross-polytope join powers $\Diamond^{n+1} = (S^0)^{\star (n+1)}$ (simplicial model of $S^n$) and proved the multiplicative Euler defect law $1 - \chi(A \star B) = (1 - \chi(A))(1 - \chi(B))$, yielding $\chi(S^n) = \sum_{k=1}^{n+1} (-1)^{k-1} 2^k \binom{n+1}{k} = 1 + (-1)^n \in \{0, 2\}$ matching the paper's synthetic Euler class $1 + (-1)^{n+1}$ on $S^{n+1}$.
   - Verified the **join pentagon coherence diagram** on concrete discrete simplicial realizations of $(A \star B) \star (C \star D)$ (`4`-fold join factors), `sym^2 = id`, `twist^2 = id`, `assoc = sym * twist * (id * sym)`, and the reflection flip identity `r * r = id` on $S^0 \star S^0 = S^1$ (`Lem. permute-reflection`).
3. **Antipodal Degree, Exact Integer Tangent Vector Fields & Adams–Hurwitz–Radon (`Thm. tau-sphere-section`):**
   - Verified antipodal degree $\deg(a_n) = (-1)^{n+1}$ across $S^n$, Euler class $\chi(\tau_{S^{n+1}}) = 1 + (-1)^{n+1}$ (even $n+1 \implies 2 \neq 0$, no section; odd $n+1 \implies 0$, section exists).
   - Verified concrete integer/rational tangent frames without zero: complex $i$-action on $\mathbb{R}^{2k} \supset S^{2k-1}$ (`1` nowhere-zero field on odd spheres), plus full orthonormal quaternion (`3` orthogonal fields on $S^3$) and Cayley octonion (`7` orthogonal fields on $S^7$) frames matching Hurwitz–Radon $\rho(n) - 1$.

## Verification Artifacts

- [`SyntheticHairyBallEulerClasses.lean`](SyntheticHairyBallEulerClasses.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) formalizing join Euler-defect multiplication $1 - \chi(A \star B) = (1-\chi(A))(1-\chi(B))$ over `Int`, $\chi(S^n) = 1 + (-1)^n$, even/odd Euler class bifurcation ($2 \neq 0$ vs $0$), `assoc` & join-pentagon coherence on abstract join-indexed face sets, involutivity $\sym^2 = \id$, $\twist^2 = \id$, $r \star r = \id$ on $\{\pm 1\} \star \{\pm 1\}$, and exact orthogonality $\langle x, Jx\rangle = 0$, $\|Jx\|^2 = \|x\|^2$ for $S^{2k-1}$, $S^3$ (quaternions), and $S^7$ (octonions).
- [`verify_synthetic_hairy_ball_euler_classes.py`](verify_synthetic_hairy_ball_euler_classes.py): Pure-stdlib zero-float exact verifier (`python3 -W error`) testing simplicial join powers $\Diamond^{n+1} \cong S^n$ ($n \le 10$), exact Mac Lane pentagon coherence across all 4-factor join tuples, Euler class $1 + (-1)^{n+1}$ vs $\binom{n+1}{k}$ alternating sums, odd-sphere complex/quaternion/octonion tangent frames, Hurwitz–Radon $\rho(n)-1$ counts, and LaTeX `\notform` gap checks.
