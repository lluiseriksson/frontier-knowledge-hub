# Bounded Halting & Observable Universality Tests (arXiv:2611.06303)

- **Paper:** *An Engineering Reading of the Bounded Halting Problem and Observable Properties of a Universal Machine* (Sergey Salishev, St. Petersburg State University)
- **Source inspected:** `main.tex` (`1-79`), `sections/04_deterministic_finite_reading.tex` (`1-100`), `sections/05_budget_branching_limit.tex` (`1-37`), `sections/06_nondeterministic_finite_reading.tex` (`1-79`), `sections/07_observable_properties.tex` (`1-156`), `sections/08_applications_machine_classes.tex` (`1-92`)
- **Domain:** Computational complexity, bounded halting, universal machine audits, LLM / Transformer / multi-agent limits

## Core Mathematical & Algorithmic Takeaways

1. **Deterministic & Stable Nondeterministic Lower Bounds (`thm:det-bound`, `cor:no-factor-shortcut`, `thm:nondet-stable`, `cor:prob-one`):**
   - On a unit-cost machine with diagonal wrapper overhead $c$, no exact decider answers $BH_T(p,x)$ within $T - c$ transitions for all large $T$.
   - For any fixed rational factor $\alpha = p/q < 1$, choosing $T \ge \lceil q c / (q - p) \rceil$ gives $\alpha T \le T - c$, ruling out any constant-factor exact shortcut (even $T/2$ once $T \ge 2c$).
   - The same bound extends verbatim to *stable* nondeterministic deciders (`NBH_T` where all halting branches agree) and probability-$1$ randomized implementations (`cor:prob-one`).
2. **Three Observable Refutation Tests (`prop:finite-halting`, `prop:deliberation`, `prop:forgetting`, `Table 1`):**
   - **Configuration Growth:** A closed deterministic machine with $C$ fixed reachable states repeats within $C+1$ transitions (`prop:finite-halting`).
   - **Unbounded Deliberation:** A fixed step cap $B$ fails $BH_T$ for any budget $T > B + c$ (`prop:deliberation`).
   - **Accessible Intermediate Data (Finite Forgetting):** Sequential systems with fixed accessible bottleneck $|S|$ fail `M_copy = {w#w}` as soon as $2^n > |S|$ by pigeonhole collision on $\{0,1\}^n$ (`prop:forgetting`).
3. **Architecture Classification Matrix (`sec:applications`, `Table 1`):**
   - Separates FSM / fixed-precision Transformer (`0,0,0`), $\varepsilon$-FSM / fixed-context CoT Transformer (`0,1,0`), single-stack PDA (`1,1,0`, LIFO forgets popped data), from universal 2-stack PDA and unbounded CSP multi-agent systems (`1,1,1`).
4. **Routing Relevance (`pc-main`, `msi`):**
   - Exact zero-float integer proofs of the rational shortcut threshold $(q - p) T \ge q c$, deterministic cycle pigeonhole $C+1$, finite-forgetting exponent $2^n > |S|$, and the 7-class `(Growth, Deliberation, LaterData)` boolean audit lattice.
