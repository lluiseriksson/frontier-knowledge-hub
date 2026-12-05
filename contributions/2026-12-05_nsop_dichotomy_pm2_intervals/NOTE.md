# Cycle #514 — Conjectural $\NSOP_3$ / $\PM^{(2)}$ Dichotomy in $\NSOP$ Theories (`arXiv:2611.36324`)

- **Paper:** *Toward a new dichotomy in NSOP theories* (`arXiv:2611.36324`)
- **Author:** Michele Bailetti (Czech Academy of Sciences)
- **Target Constructions, Graph Realizations & Model-Theoretic Lemmas Verified:**
  1. **$\SOP_3 \iff$ Interval-Graph Realization & $\OP \iff$ Interval-Graph Coding (`Sec. 3`):**
     - Verified closed-interval $\Int(n)$ encoding $\psi(x; b_I)$ for $\SOP_3$ (`I \cap I' \ne \emptyset`, `a_{3k+1}` witness) and $\OP$-coding formula $\theta(xy, x'y')$.
  2. **Explicit $\PM^{(2)}$ Formulas in $\SOP_n$ / $\NSOP_4$ Theories (`Sec. 3`):**
     - Verified bipartite $K_n$-free realization (`G'`), tournament-free oriented bipartite Henson DAGs (`G'`), $2$-nilpotent Lazard Lie Algebra Jacobi identity `[[d, a_v], b_w] = 0 \ne d_{v,w}` with flag grading `[P_i, P_j] \subseteq P_{i+j}`, odd-cycle-free / directed-cycle-free blowups for $\U_n$ and $\vec{\U}_n$, discrete $\{1, 2\}$-metric ($n$-th root of $K_\omega$), and exact `Fraction(1,3)`/`Fraction(2,3)` rational Urysohn sphere triangle inequalities.
  3. **Normality & Pair Independence in Free Amalgamation Theories (`Sec. 4`, `lem:pairsofIndeptuples`, `thm:freeamwithSOP3isPM^2`):**
     - Verified how normality `A \ind_C B \implies AC \ind_C B` + full transitivity + symmetry yields independence of closed pairs `(b_{2i} b_{2i+1})_{i<\omega}`, and verified exact acyclic length bound `> N` on the directed bipartite blowup `G'` under Mutchnik's $\mathbf{H}(N)$ collapse.
  4. **Forbidden-Subgraph Interval Constructions (`Sec. 5.2`):**
     - Constructed exact integer interval assignments for the infinite families of interval graphs $G_{T_2}$, $G_{X_{31}}$, and $G_{XF_2^1}$ (`n = 3` rows) verifying edge-by-edge agreement with lines `1031`, `1103`, `1237` and verifying forbidden non-intervality (minimal forbidden induced subgraphs $C_4, T_2, X_{31}, XF_2^1$).

## Source Errata & Typos Identified (`main.tex`)
- **Substantive subscript/loop-bound typos caught:**
  - Line `297`: `$a_{k+1}$` instead of `$a_{3k+1}$` (defined on line `296` as `a = a_{3k+1}`, required for `3l_j < 3k+1 < 3r_j+2`).
  - Line `846`: `\bar{a}_C = a_C^0 ... a_C^{N-1}` conflicts with line `841` index bound `i < N - 2` (should be `a_C^{N-3}`).
  - Line `1153` (`X_{31}` proof): `\theta(x; \bar{y}) = \bigvee_{i<4} \psi(x, y_i)` drops the 5th coordinate `y_4 = e_j` used on line `1154`–`1155` (should be `i < 5`).
  - Line `1272` (`XF_2^1` proof): `\theta(x; \bar{y}) = \bigvee_{i<3} \psi(x, y_i)` drops the 4th coordinate `y_3 = d_j` used on line `1274`–`1275` (should be `i < 4`).
- **Minor TeX/spelling typos:** Line `202` `realize` (`realizes`), line `412` `it in inconsistent`, line `496`/`522` `more then` / `apart form` / `odd cycle`, line `674` `b_{2_i}` (`b_{2i}`), line `675` missing closing `}` in `(b_{2j}b_{2j+1)_{j<i}`, line `751` `ab_{i_0}^0 b_{i_1}^0` (`b_{i_0}^1`), line `1010` `omtis`.

## Verification Artifacts
- Pure-stdlib finite-graph bipartite/DAG/interval/metric & `Fraction` Urysohn verifier: [verify_nsop_dichotomy_pm2_intervals.py](verify_nsop_dichotomy_pm2_intervals.py)
- Zero-axiom Lean 4.36.0 formalization (`20` theorems): [NsopDichotomyPM2Intervals.lean](NsopDichotomyPM2Intervals.lean)
