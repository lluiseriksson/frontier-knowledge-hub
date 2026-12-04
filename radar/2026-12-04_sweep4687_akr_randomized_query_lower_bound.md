# Sweep #4687 — $\Omega(n^{7/5})$ Randomized Query Lower Bound for Monotone Graph Properties (`arXiv:2612.06110`, Cycle #313)

- **Date:** 2026-12-04
- **Author & Paper:** Xiaoming Sun (ICT CAS / UCAS), *An $\Omega(n^{7/5})$ Randomized Query Lower Bound for Monotone Graph Properties*, `arXiv:2612.06110` (`cs.CC` / `math.CO`)
- **Contribution:** [#4585 — `contributions/2026-12-04_akr_randomized_query_lower_bound/NOTE.md`](../contributions/2026-12-04_akr_randomized_query_lower_bound/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4710` | **Lemma ID:** `LEM-2026-12-04-333315673`
- **Verification:** Clean pass audit — pure-stdlib zero-float `int`/`Fraction` verifier `OVERALL: ALL PASS` (`6 ms`, SHA-256 `47cb5ec2084c24adf39cbc746845f6da69de508b3778f9223b26fb4284209bb7`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Formalized Contributions
1. **Coupling & Potential-Driven Degree Bound (`Lemmas 3–4`, `T1`–`T7`):** Certified zero-error truncation ($R_{1/3} \le 3 R_0 + 1$), $|P| \le 3t$, heavy-row count $< r/4$, strict potential descent $k(r+1)^{\Delta-1} < (r+1)^\Delta$, and quadratic degree envelope $\Delta r^2 \le 600(r+t)^2$.
2. **Checkerboard Propagation & Corner Witness (`Lemmas 5–9`, `T8`–`T14`):** Verified nonpacking tradeoff, step-descent on free rectangles, paired long/short checkerboard propagation, and exact $5 \times 3$ block-shift dominance isolating corner witness $E \subseteq S \times (C \setminus \{c\})$ on symmetric $U' \times (C \setminus \{c\})$.
3. **Packing & $n^{7/5}$ Split Reduction (`Lemmas 10–11`, `Theorems 1–2`, `T15`–`T20`):** Verified subset-packing $\binom{d}{k} \le (ed/k)^k$, $k$-th root cancellation, integer exponent $n^7 \le C t^5$, and bounded-error Gröger split cases ($k^3 < 4B_*^2$ and $k^3 \le k^4 < 16B_*^2$).
