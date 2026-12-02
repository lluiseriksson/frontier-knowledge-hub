# Radar Sweep #237 — $K_{1,2}$-Isolation in Triangle-Free Cubic Graphs (`arXiv:2611.39474`)

- **Date:** 2026-12-02
- **Target Paper:** Yasemin Büyükçolak & Fatih Yetgin, *"$K_{1,2}$-Isolation in Triangle-Free Cubic Graphs"* (`arXiv:2611.39474`)
- **Contribution:** [`contributions/2026-12-02_k12_isolation_cubic_sharp/NOTE.md`](../contributions/2026-12-02_k12_isolation_cubic_sharp/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-02-262`

## Key Breakthroughs
1. **Complete OEIS A014371 Classification Through Order 16 (`816/816` graphs):**
   - $n = 8$ (`2/2`): equality set is $\{H_2, M_8\}$ ($M_8$ is nonbipartite, girth 4, vertex-critical — overlooked in Section 4 despite Prop. `prop:mobius-isolation`).
   - $n = 12$ (`22/22`): equality set is $\{H_3, K_{12}\}$ where **$K_{12} = H_3(\mathrm{ab}(0,1))$** is a **brand-new unique** nonbipartite equality graph of order 12 (girth 4, $(c_4, c_5, c_6) = (1, 6, 12)$, `max_cut = 16`, vertex-critical).
   - $n = 16$ (`792/792`): equality set is $\{H_4, M = \mathrm{GP}(8,3), J\}$, proving $J$ is the **unique** nonbipartite equality graph of order 16.
2. **Unified `ab`-2-Switch Characterization & Order-20 Cutoff:** $M_8 \cong H_2(\mathrm{ab}(0,1))$, $K_{12} = H_3(\mathrm{ab}(0,1))$, and $J \cong H_4(\mathrm{ab}(0,1), \mathrm{ab}(2,3))$. Exhaustive sweeps establish 0 hits across all `676` `ab/cd` matching switches on $H_5$ ($n=20$), `108` nonbipartite single 2-switches on $M$, and `300` 2-sums of $\{K_{3,3}, P_{10}, M_{10}\}$.
3. **Maximum-Cut Rigidity & Problem 2 Dichotomy:** Every maximum cut of any connected triangle-free cubic equality graph satisfies $\gamma_t(F) = n/2$ and balanced halves $|D \cap A| = |D \cap B| = n/4$ (verified on all `19/19` max-cuts of $M_8, K_{12}, J$). All `7/7` equality graphs of order $\le 16$ (`88/88` deletions) are vertex-critical (affirming Problem 2 through $n = 16$), while $K_{12} - v$ ($v \in \{8, 9, 10, 11\}$) exhibits an exact obstruction to arbitrary-max-cut proofs ($\gamma_t(F_v) = 6 > \lfloor 11/2 \rfloor = 5$ on a size-13 max-cut).
4. **Verification:** Zero-float verifier `verify_k12_isolation_cubic_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `f2fa78d962f5a4aa6c1bef46fc8d9f20e18c197e462be00b13b306c5c9b7ecca`) + Lean 4.36.0 `K12IsolationCubicSharp.lean` (**18/18** theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `10/18` `[propext]`-only `decide`).
