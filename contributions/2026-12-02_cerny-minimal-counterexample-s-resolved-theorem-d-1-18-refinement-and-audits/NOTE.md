# Minimal Counterexamples to the Černý Conjecture: Author-Notifiable $s$-Resolved Refinement of Theorem D (`1/8 -> 1/18` Fibre Budget & `s = 5` Phase Transition) and Exact Automaton Audits

## Original Author Attribution & Provenance

- **Source paper:** Emanuele Rodaro (Politecnico di Milano) & Riccardo Venturi (Center for Mathematics and Applications — NOVA Math), *"On the structure of possible minimal counterexamples to the Černý conjecture"*, [arXiv:2612.02285](https://arxiv.org/abs/2612.02285) (2026).
- **Original authors' core contributions (strictly credited to Rodaro & Venturi):**
  - Proof that every minimum-state counterexample is simple, quasi-simple, or radical with completely $0$-simple residual core whose local groups $G_e$ are nontrivial and act faithfully and primitively on $Qe$ (Theorem A / Theorem `thm:primitive-residual-cores`), plus the fixed-point relaxation (Theorem B / Theorem `thm:trivial-unique-core`).
  - Simple-case former-rank reset bound $\rt(\mathcal{A}) \le \lfloor\frac{n-1-h}{r-1}\rfloor D(2,r,n) \le \frac{n(n-1)^2}{r(r-1)^2}$ (Theorem C, giving $n(n-1)^2/12$ for $r \ge 3$ and $n(n-1)^2/80$ when $Z(G_e)=1$ and $R_{\mathcal{K}}$ is non-simple).
  - Asymptotic cubic reduction $c_{\mathrm{all}} \le \max\{c_{\mathcal{E}_2}, 1/8\}$ (Theorem D / Theorem `thm:cubic-rank-two-reduction`) via the uniform fibre budget $(b-1)P \le n^3/8$ (Lemma `lem:uniform-fibre-budget`), and concrete structural examples (`ex:radical-nontrivial-core`, `ex:fixed-point-C2`, `ex:balanced-cuts`).

## Our Author-Notifiable $s$-Resolved Refinement of Theorem D & Formal Verification (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **$s$-Resolved Fibre Budget (`2.25x` Drop for $s \ge 3$) & `s = 5` Phase Transition (`s_resolved_fibre_budget_225x_refinement`):**
   - For any monolith $\sigma$ with $s = |Q/\sigma| \ge 2$ classes of sizes $c_1 + \dots + c_s = n$ and minimum class size $b = \min_j c_j \ge 2$, mass-transfer convexity (`partition_pair_sum_convexity_transfer`) gives
     $$(b-1)P_\sigma \le n^3\,\psi_s\!\left(\frac{b}{n}\right), \qquad \psi_s(\beta) = \frac{\beta}{2}\bigl((s-1)\beta^2 + (1-(s-1)\beta)^2\bigr), \quad \beta \in \left(0, \frac{1}{s}\right].$$
   - We prove exact sum-of-squares certificates for **every** $s$:
     - $s = 2$: $\frac{1}{8} - \psi_2(\beta) = \frac{(1-2\beta)((1-\beta)^2+3\beta^2)}{8} \ge 0$ (attained at balanced $b = n/2$); moreover, since $|Q/\sigma| = 2$ implies $\rt(\mathcal{A}/\sigma) \le 1$, the $s = 2$ case is **completely non-recursive**.
     - $s = 3$: $\frac{1}{18} - \psi_3(\beta) = \frac{(1-3\beta)((1-3\beta)^2+9\beta^2)}{18} \ge 0$ (**`2.25x` tighter** than $1/8$!).
     - $s = 4$: $\frac{1}{32} - \psi_4(\beta) = \frac{(1-4\beta)((1-6\beta)^2+12\beta^2)}{32} \ge 0$ (**`4x` tighter** than $1/8$!).
     - Universal $s \ge 4$: $\psi_s(\beta) \le \frac{1}{6(s-1)} \le \frac{1}{18}$ via $1 - 3\bigl(\frac{u^3}{3} + u(1-u)^2\bigr) = (1-u)\bigl((1-u)^2 + 3u^2\bigr) \ge 0$ for $u = (s-1)\beta \in [0, 1]$.
   - **Critical phase transition at $s = 5$:** the discriminant of $2\psi_s'(\beta) = 3s(s-1)\beta^2 - 4(s-1)\beta + 1$ is $4(s-1)(s-4)$ — negative for $s=2,3$, zero at $s=4$, and positive for $s \ge 5$, yielding an exact interior-boundary tie $\psi_5(1/10) = \psi_5(1/5) = 1/50$ at $s = 5$ and strict non-uniform interior overtaking of the balanced partition for **all** $s \ge 6$ (e.g., $\psi_6(1/12) = 1/64 > 1/72 = \psi_6(1/6)$).
   - **Refinement of Theorem D:** The **entire** $1/8$ ceiling in Theorem D arises exclusively from 2-class monoliths ($s = 2$). For strongly connected synchronizing automata without a 2-class monolith, the fibre budget drops to $1/18 < 1/12$, tightening the asymptotic cubic reduction to $c_{\mathrm{no\text{-}2\text{-}monolith}} \le \max\{c_{\mathcal{E}_2}, 1/12\}$ (matching Theorem C's $r \ge 3$ simple bound).
2. **Universal Theorem C, Vertical-Suffix & Envelope Induction Proofs (`CernyMinimalCounterexampleSharp.lean`):**
   - `weighted_mediant_exists`: universal proof of Corollary `cor:simple-former-rank-sharp`'s weighted mediant $\exists i,\; m_i R \le d_i N$ for arbitrary lists of positive factors.
   - `theorem_c_denominators_and_vertical_suffix` & `envelope_cubic_induction_bounds`: universal proofs of $r \ge 3 \implies r(r-1)^2 \ge 12$, $r \ge 5 \implies r(r-1)^2 \ge 80$, Proposition `prop:vertical-suffix`'s identity $(s-1)^2 + (n-s)(n-1) = (n-1)^2 - (n-s)(s-1)$, and Lemma `lem:envelope`'s cubic induction bounds `(H1)–(H3)`.
3. **Exact Finite-State Automaton Audits (`verify_cerny_minimal_counterexample_structure_sharp.py`):**
   - Independently constructed and audited the full transition monoids, congruence lattices, reset words, and local groups of `ex:radical-nontrivial-core` ($n=4$, $\rt=2$, $G_a \simeq C_2$), `ex:fixed-point-C2` ($m=2, r=5, n=15$, $r^3=125 > 84$, $G_d \simeq C_4$ fixing $f_0$), and `ex:balanced-cuts` ($b=4, s=2, n=8$, $G_{t_0} \simeq C_2$), plus exhaustive integer-partition verification of $(b-1)P/n^3$ for $s = 2,\dots,7$.

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_cerny_minimal_counterexample_structure_sharp.py`](src/verify_cerny_minimal_counterexample_structure_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 27104e07bf6409f7`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/CernyMinimalCounterexampleSharp.lean`](lean/CernyMinimalCounterexampleSharp.lean) — 6 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
