# Cycle #559 — Complexity Transfer from Classical Fragments to Modal Predicate Logics of Finite Kripke Frames

- **arXiv:** [`2611.35606`](https://arxiv.org/abs/2611.35606) ([cs.LO] / [math.LO])
- **Author:** Dmitry Shkatov
- **Domain:** Modal Predicate Logic / Counting Quantifiers / Finite Kripke Frames / Descriptive Complexity
- **Slug:** `modal_counting_finite_frames`

## Paper Summary & Computational Audit Findings

Shkatov proves that over any fixed (or input) finite Kripke frame $\mathfrak{F} = \langle W, R \rangle$ with possibly infinite expanding (`xd`) or locally constant (`cd`) domains, the two-variable ($\mathbf{FO}^2$, $\mathbf{C}^2$), one-variable ($\mathbf{C}^1$), fluted ($\mathcal{FL}, \mathcal{FL}_{\mathrm{C}}$), guarded ($\mathcal{GF}$), and monadic ($\mathbf{ML}_{\mathrm{C}}^{\mathit{mon}}$) predicate logics preserve both exact complexity bounds (in polynomial time equivalence with their classical counterparts) and the finite domain property, while establishing optimal size bounds via capped histograms:

1. **Modal Types & Frame-Topology Cardinality Bounds (`Sec. 5.1`, `eq. (numtypes)`–`(numtypes-cd)`):**
   - Verified `Typ(F, s)` conditions `(T1)`–`(T3)` by direct subset enumeration over concrete Kripke topologies (single world, 2- and 3-world directed chains, 3-world diamond, disconnected component graphs, discrete antichains): exact match to $\sum_E 2^{s|E|} \le (2^s+1)^{|W|}-1 < 2^{(s+1)|W|}$, collapsing to $2^{s|W|}$ for connected `cd`-frames.
2. **Executable Capped-Histogram Evaluation & `Ex. (hist)` Model Checking (`Lem. canonical`, `Lem. eval`, `Cor. capped-agree`):**
   - Implemented BOTH exact first-order Kripke semantics ($\mathfrak{M}, w \Vdash^g \psi$ over `xd`/`cd` models with equality and counting quantifiers $\exists^{\ge M}$) AND Shkatov's symbolic capped-histogram semantics ($\mathfrak{h}^{\kappa_\varphi}_{\mathfrak{M}}, w \Vdash^\tau \psi$) at $\kappa_\varphi = M_\varphi + v_\varphi - 1$.
   - Reproduced `Ex. (hist)` verbatim ($\mathfrak{F}: u \to w$, $\varphi = \exists x\,(P_1(x) \land \Diamond \exists^{\ge 2} y\,(\neg P_1(y) \land x \ne y))$, $|\operatorname{Typ}(\mathfrak{F}, 1)| = 6$, refutation at $\mathfrak{h}(t_a) = 1$, satisfaction at $\mathfrak{h}(t_a) = 2$), plus fuzz-verified exact truth equivalence across inflated models whose raw type counts exceed $\kappa_\varphi$.
3. **Parameterwise Optimality of $\kappa_\varphi = M_\varphi + v_\varphi - 1$ (`Rem. cap`, `Prop. classical-counting (3)`):**
   - Verified `Rem. cap` counterfactual indistinguishability: domain $\{1,\dots,M+v-2\}$ vs $\{1,\dots,M+v-1\}$ yield identical $(M+v-2)$-capped histograms while separating $\theta_{M,v}$.
   - Constructed and verified `Prop. classical-counting (3)` witnessing sentence $\bigwedge_{S \subseteq \{1,\dots,s\}} \theta^S$ over $s \in \{0,1,2\}$, confirming satisfaction at cardinality $(M+v-1)\cdot 2^s$ and exhaustive unsatisfiability below that threshold for small $(s, M, v)$.

## Verification Artifacts

- [`ModalCountingFiniteFrames.lean`](ModalCountingFiniteFrames.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`) proving the inductive inequality $(2^s+1)^w - 1 < 2^{(s+1)w}$, universal monotonicity for finite-domain bounds, capped-histogram idempotence and admissibility equivalence, universal pigeonhole witness guarantee $\kappa_\varphi - c_t(\tau_0) \ge M_\varphi$, parameterwise lower-bound summation $\ge (M+v-1)\cdot 2^s$, and concrete checks of `Ex. (hist)` and `Rem. cap`.
- [`verify_modal_counting_finite_frames.py`](verify_modal_counting_finite_frames.py): Pure-stdlib exact verifier (`python3 -W error`, zero floats) independently enumerating `Typ(F, s)`/`Typ^{cd}(F, s)`, running dual Kripke + capped-histogram evaluators across `xd`/`cd` models, testing `Ex. (hist)` and inflated domain invariance (`Lem. eval`), and verifying `Rem. cap` + `Prop. classical-counting (3)` optimality witnesses.
