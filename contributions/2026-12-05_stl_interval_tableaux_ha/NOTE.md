# Cycle #545 — Interval-Based Tableaux for Signal Temporal Logic over Finite Signals

- **arXiv:** [`2611.40900`](https://arxiv.org/abs/2611.40900) ([cs.LO] / [cs.FL])
- **Authors:** Geunyeol Yu, Jia Lee, Kyungmin Bae (Pohang University of Science and Technology)
- **Domain:** Formal Verification / Signal Temporal Logic / Hybrid Automata
- **Slug:** `stl_interval_tableaux_ha`

## Paper Summary & Audit Notes

Yu, Lee & Bae construct a finite timed tableau $\tableau{\varphi}{}$ for bounded-horizon Signal Temporal Logic ($\STL$) over continuous-time finite signals by unfolding temporal operators across intervals of stable truth rather than discrete instants, then compile $\tableau{\varphi}{}$ into a backend-agnostic hybrid automaton $\hatableau{\varphi}{\tau}$ for robust $\STL$ model checking:

1. **Interval Predicates, Scopes & Non-Singularity (`Sec. 3.1`):**
   - Introduces unclocked $\ipstl{\varphi}$ and clocked predicates $\intvpredupT{c}{\upLc}{\bothtemp_I \varphi}$, $\intvpredT{c}{d}{\upLc}{\dnLc}{\bothtemp_I \varphi}$ with quarter-tuple scopes $\langle \ltLc, u, v, \rtLc \rangle$ tracking open/closed endpoint flags ($\strue$/$\sfalse$).
   - **Inverted scopes:** When backward clock shifts cross ($u > v$), $\intvpred\eventually_I \varphi$ is vacuously satisfied ($\intv{\ltLc}{u}{v}{\rtLc} = \emptyset$), whereas $\intvpred\always_I \varphi$ remains non-vacuous whenever $u + \inf I \le v + \sup I$ still defines a nonempty interval.
   - Timed intervals $I$ are explicitly restricted to **non-singular** closed intervals ($\sup I > \inf I$), guaranteeing non-zero denominator in Ferrère et al.'s interval resolution $r(I) = \lceil \sup I / (\sup I - \inf I) \rceil$.
2. **Exact Interval-Merge Condition (`Lem. intv-merge`):**
   - Two clocked predicates $\intvpredT{c_1}{d_1}{m_1}{m'_1}{\bothtemp_I \varphi}$ and $\intvpredupT{c_2}{m_2}{\bothtemp_I \varphi}$ merge equivalence-preservingly into $\intvpredupT{c_1}{m_1}{\bothtemp_I \varphi}$ iff $\alpha(d_1) \ltDash{m'_1 \vee m_2} \alpha(c_2) \ltDash{m_1 \vee \neg m_2} \alpha(c_1)$. Specifically, when $\alpha(d_1) = \alpha(c_2)$ with both inner markers open ($m'_1 = \sfalse, m_2 = \sfalse$), merging fails because the boundary instant $u - \alpha(d_1)$ is omitted from their union.
3. **Closure Soundness, Termination & Resolution Bounds (`Sec. 4`):**
   - Structural complexity $\comp{p}$ assigns $+1$ to clocked temporal predicates, $+2$ to unclocked temporal/binary operators, and strictly decreases across every rule branch (`Lem. complexity-reduced`), ensuring finite termination (`Lem. expansion-termination`).
   - Using `intv-merge`, accepting runs need only $O(|\varphi| \cdot r(\varphi))$ clocks/predicates and at most $2^{O(|\varphi| \cdot r(\varphi))}$ states (`Thm. finite-tableau`).
4. **Hybrid Automaton Semantic Gap & Well-Behavedness (`Sec. 5`):**
   - Tableau left-open intervals $(a,b)$ and $(a,b]$ conflict with left-closed flow invariants $[a,b)$ unless every atomic function evaluation $f \circ \sigma_f$ is right-continuous (*well-behaved* signals, guaranteed when system flows and predicate functions $f$ are continuous), and bounded consecutive zero-time jumps (`Prop. zero-jump`) keep trajectory equivalence.
5. **Empirical Summary Reported (`Sec. 6`):** Evaluates `16` hybrid models (`8` linear + `8` nonlinear) $\times$ `3` formulas (`48` instances, `3600s` timeout) across `SpaceEx`, `SAT-Reach`, `dReach`, `Flow*` vs `STLmc`, plus `170` random formulas (size `2–13`, depth $\le 5$) yielding minimized automata of `4–97` states in $< 100\text{s}$.

## Verification Artifacts

- [`StlIntervalTableauxHa.lean`](StlIntervalTableauxHa.lean): 20 constructive theorems in Lean 4.36.0 (`-DwarningAsError=true`, `#print axioms` audited: `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
- [`verify_stl_interval_tableaux_ha.py`](verify_stl_interval_tableaux_ha.py): Pure-stdlib exact `Fraction` verifier (`python3 -W error`, zero floats) validating `intv-merge` across all marker/endpoint combinations, inverted-scope semantics, expansion complexity strict decrease, `ceil` resolution bounds, and tableau reduction metrics.
