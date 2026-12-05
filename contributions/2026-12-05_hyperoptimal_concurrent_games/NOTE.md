# Cycle #554 — Beyond Optimality: Hyperoptimal Strategies in Concurrent Games

- **arXiv:** [`2611.39856`](https://arxiv.org/abs/2611.39856) ([cs.GT] / [cs.LO])
- **Authors:** Ali Asadi, Léonard Brice, Thomas A. Henzinger (Institute of Science and Technology Austria — ISTA)
- **Domain:** Concurrent Recursive Games / Game Theory / Formal Verification Complexity ($\mathrm{P}$, $\exists\mathbb{R}$, $\mathrm{PSPACE}$)
- **Slug:** `hyperoptimal_concurrent_games`

## Paper Summary & Structural Highlights

Asadi, Brice, and Henzinger formalize and completely characterize **hyperoptimal strategies** ($\sigma$ such that $\inf_\tau \mathbb{E}_{\sigma\tau}(\mu) = v$ yet $\forall \tau,\ \mathbb{E}_{\sigma\tau}(\mu) > v$, i.e., optimal strategies admitting **no best response**):

1. **Four Quantitative Threshold Problems & Non-Duality (`Sec. 1`, `Figs. 1–2`):**
   - Strict value ($v > \alpha$), strict strategy ($\exists \sigma\,\forall \tau,\ \mathbb{E}_{\sigma\tau} > \alpha \iff v > \alpha \lor (v = \alpha \land \sigma\text{ hyperoptimal})$), non-strict strategy, and non-strict value ($v \ge \alpha$) form a strict hierarchy.
   - Contrary to naive duality suggested by *hide-or-run* (`v = -1`: Bertrand lacks optimal, Ada has hyperoptimal via secret coin / $p_n = 2^{-n-2}$), the **explosive snowballs** variant (where hitting a hiding runner pays `-0.5` instead of `-1`) has $v = -1/2$ where **neither** Bertrand has an optimal strategy **nor** Ada has a hyperoptimal strategy:
     - On `explosive snowballs`, the polytope $P = \{(x_{\text{throw}}, 1 - x_{\text{throw}}) : \cons_{\text{run}}(x) = x_{\text{throw}} - 1/2 \ge 0,\ \cons_{\text{hide}}(x) = 0\}$ restricts $x_{\text{throw}} \in [1/2, 1]$, excluding the sole stalling action `wait` ($\delta(s_0,\text{wait},\text{hide})=s_0$), so $A_{\text{stall}} \cap P = \emptyset$!
2. **Absorbing Games Characterization & Polytime Algorithm (`Sec. 4` & `Sec. 6.1`):**
   - For memoryless $(x,y)$, $\mathbb{E}_{xy}(\mu) = \operatorname{imm}(x,y) / \operatorname{abs}(x,y)$ when $\operatorname{abs}(x,y) > 0$, else $0$.
   - Constraint polytope $P = \{x \in \Delta(A) : \forall b,\ \cons_b(x) = \operatorname{imm}(x,b) - v \cdot \operatorname{abs}(x,b) \ge 0\}$ is nonempty (`Lem. 4.2`).
   - If $v \ge 0$, Ada never has a hyperoptimal strategy (`Thm. 4.6`). If $v < 0$, Ada has a hyperoptimal strategy **iff** there exists a stalling memoryless $p \in P$ ($\delta(s_0, a, b)(s_0) = 1$ for all $a \in \operatorname{Supp}(p), b \in B_{\text{crit}}$); mixing $p$ with a relative-interior $p^\circ \in \operatorname{relint}(P)$ via a secret fair coin is always hyperoptimal (`Thm. 4.9`).
   - Deciding strict rational threshold $\alpha$ requires solving at most $|B| + 2$ rational linear programs, hence **$\in \mathrm{P}$** (`Thm. 6.1`).
3. **Negative Recursive Games Characterization & $\exists\mathbb{R}$ Complexity (`Sec. 5` & `Sec. 6.2–6.3`):**
   - Using locally optimal constraints $P_s$, relative-interior $p^\circ_s$, critical actions $B^s_{\text{crit}}$, target $T = S_{\text{Abs}} \cup \{s : v_s = 0\}$, and reachability rank $r: S \to \{0,\dots,|S|\}$ in auxiliary game $\bar{\mathcal{G}}$ (`Lem. 5.6`), Ada has a hyperoptimal strategy **iff** $s_0 \notin W$ (Bertrand's almost-sure reaching set for $T$), realized by a **statewise fair-coin mixture** of memoryless $(p, p^\circ)$ (`Thm. 5.8`).
   - Encoding the 5-condition polynomial certificate `(u, p, q, r)` puts the strict strategy problem in $\exists\mathbb{R} \subseteq \mathrm{PSPACE}$ (`Thm. 6.2`), while Etessami–Yannakakis's reachability reduction yields **square-root-sum-hardness** (`Thm. 6.5`).

## Verification Artifacts

- [`HyperoptimalConcurrentGames.lean`](HyperoptimalConcurrentGames.lean): 20 zero-axiom constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- [`verify_hyperoptimal_concurrent_games.py`](verify_hyperoptimal_concurrent_games.py): Pure-stdlib exact `Fraction` verifier (`python3 -W error`, zero floats) validating `hide-or-run` survival product bounds, `explosive snowballs` polytope $P = [1/2, 1]$ exclusion of stalling action `wait`, absorbing finite-horizon geometric series vs $\operatorname{imm}/\operatorname{abs}$, relative interior support inclusion, and 5-condition $\exists\mathbb{R}$ certificates.
