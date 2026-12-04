# Sweep #3334 — Complete Zero-Dependency Lean 4 Formalization of $R(P) \ge 22$, Strict $2^{21}$-Extension Maximality & Unique Generalized-Sachs Optimality for McCarthy (`arXiv:2612.06228`)

- **Date:** 2026-12-04
- **Paper:** Dermot McCarthy, *On the Ramsey number of the Petersen graph*, `arXiv:2612.06228` (`math.CO`)
- **Contribution:** [#3243 — `contributions/2026-12-04_petersen_ramsey_sachs21/NOTE.md`](../contributions/2026-12-04_petersen_ramsey_sachs21/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-3357` | **Lemma ID:** `LEM-2026-12-04-333315640`
- **Verification:** Pure-stdlib zero-float exact verifier `OVERALL: ALL PASS` (`21709 ms`, SHA-256 `e50278debc41b40502ea81530e2d3b6bd69f039f2b161ccc77411e31beba2d95`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Contributions
1. **Complete Self-Contained Lean 4.36.0 Proof of $R(P) \ge 22$ (`0 Classical.choice`, Axiom-Free Core!):** Proves $S_{21}$ is simple, $10$-regular, self-complementary (explicit bijection on all `210` pairs), and Petersen-free via the exact 5-class quotient template $T_5$ (`(5,5,5,5,1)`), PLUS exhibits an explicit 10-vertex Petersen subgraph `[1,5,2,9,6,10,24,13,17,21]` inside $S_{25}$ proving $k = 5$ is sharp across all Sachs graphs $S_{4k+1}$.
2. **Strict Maximality of $S_{21}$ Across ALL $2^{21} = 2{,}097{,}152$ One-Vertex Extensions to $K_{22}$:** Exploiting $S_5^4$ symmetry, all $2^{21}$ extensions collapse into `2,592` orbits `(r0,r1,r2,r3,rc)`; exact backtracking proves **`0 / 2,592` orbits** avoid a monochromatic Petersen graph!
3. **Unique Global Optimality of `(5,5,5,5; 1)` Across ALL Asymmetric Generalized Sachs Colorings:** Exact Pareto-minimal $P \to T_5$ profiles (`38` red, `70` blue) prove `n = 21` with **unique maximizer `(5,5,5,5; 1)`** (driven by $\alpha(P)=4, \tau(P)=6 \implies P \hookrightarrow K_6 \vee I_4$, $P \not\hookrightarrow K_5 \vee I_5$).
4. **Exact Obstructions Explaining the 20-Year Gap (2006–2026):** Proves $\operatorname{Hom}(P, C_5) = \varnothing$ (axiom-free, max P-free $C_5[K_{s_i}]$ has `n = 18`), **zero** Petersen-free circulants for all `n = 19..25` (unique `S={2,4,6,8}` at `n=18`), **zero** $\mathbb{Z}_5^2$ Cayley hits (`n=25`), and 1-line `R(P) >= 20` via $K_9 \sqcup K_9 \sqcup K_1$.
