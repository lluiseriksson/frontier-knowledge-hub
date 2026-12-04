# Sweep #4696 — Flip Colouring & Open Problem 7 Breakthrough: Exact $b(2)=3$ and Exponential-to-Linear $b(t) \le 4t-1$ Collapse (`arXiv:2312.08777`, Cycle #322 — 5,400 Milestone)

- **Date:** 2026-12-04
- **Authors & Paper:** Yair Caro, Josef Lauri, Xandru Mifsud, Raphael Yuster & Christina Zarb, *Flip colouring of graphs*, `arXiv:2312.08777` (`math.CO`) · Target `caro-2312.08777-prob7`
- **Contribution:** [#4594 — `contributions/2026-12-04_flip_colouring_t_nbhd/NOTE.md`](../contributions/2026-12-04_flip_colouring_t_nbhd/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-4719` (plus Yang–Mills `lenovo-ym` briefing `OPP-2026-12-04-4720`) | **Lemma ID:** `LEM-2026-12-04-333315682`
- **Verification:** **OPEN PROBLEM 7 BREAKTHROUGH (`b(2)=3` exact, `2^{t+1}-1 -> <= 4t-1`) + THM 4.1 SHARPENING** — pure-stdlib zero-float BFS & closed-form verifier `OVERALL: ALL PASS` (`931 ms`, SHA-256 `01071e139b0135bb998d97419b1c61a5ed8aa4be150f39e051dfeb37a9cd1ea9`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Breakthroughs & Findings Verified
1. **Exact Resolution of Open Problem 7 at $t=2$ (`b(2) = 3`, `T1`–`T5`):** Proposition 3.2 gives $b(t) \ge 3$ for all $t \ge 1$; explicit $64$-vertex $\mathrm{Cay}(\mathbb{Z}_2^6; B\cup R)$ with $|B|=3, |R|=4$ is exhaustively BFS-verified on all 64 vertices to satisfy $e_{1,1}[v]=6>4=e_{2,1}[v]$ and $e_{1,2}[v]=30>28=e_{2,2}[v]$, proving **$b(2) = 3$ identically** (while $r=5$ fails at $s=2$ since $36 < 40$).
2. **Exponential-to-Linear Collapse $b(t) \le 4t-1$ (`T6`–`T11`, `T20`):** Removing Theorem 6.1's spurious hypothesis $t < s$ extends $\Delta_1(j)-\Delta_2(j) = [\binom{b+1}{2} - r - (b-1)j]\binom{r}{j}$ to all $1 \le j < r$; cumulative BFS on 2,048 vertices at $s=3$ ($b=7,r=8$) reaches $t=5$ (`b(3),b(4),b(5) <= 7` vs $15, 31, 63$), $s=4$ reaches $t=10$ (`b(10) <= 15` vs $2047$), and $2^{\lceil\log_2 t\rceil+1}-1 \le 4t-1$ holds for all $t \ge 2$.
3. **Sharpening Theorem 4.1 & Section 3–5 Audits (`T12`–`T19`):** Combining $e_2+e_3 \le 2e_1-3$ tightens $a_3 < 2a_1^2$ to $a_2+a_3 \le 2a_1^2 - 3$ (`a_3 <= 2a_1^2 - a_1 - 4`), and Corollary 3.5 (952 cases), Theorem 4.3 ($m(4)=16$), Theorem 5.1, and Theorem 5.2 check out cleanly.
