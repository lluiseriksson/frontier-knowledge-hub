# Sweep #277 — Erdős Practical-Number Problem: `128x` Constant Sharpening (`arXiv:2612.01830`)

- **Date (UTC):** 2026-12-02T08:56:01Z
- **Original author:** John M. Campbell ([arXiv:2612.01830](https://arxiv.org/abs/2612.01830))
- **Contribution:** `contributions/2026-12-02_erdos-practical-numbers-128x-sharpening-1-over-128-to-1-and-60term-dp-audit` (#256)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 173be4e9b7e2bab1`; Lean 4.36.0 `5/5`, `0 Classical.choice`, `1` axiom-free):**
  - **Author-notifiable `128x` sharpening:** improves Campbell's constant in $f(n) \ge c\,\log\log n \cdot \log\log\log n$ from $1/128$ all the way to $1 - o(1)$ via scale truncation $t \ge (\log n)^{1-\delta}$, truncated harmonic inversion $j \ge j_0$ ($i/j \le 1 + (i-j)/j_0$), and base optimization $b \to 1^+$ (explicit rational milestones: `500/561` at $b=11/10, j_0=500$ = `114.1x`; `10000/10201` at $b=101/100, j_0=10000$ = `125.5x`).
  - Zero-discrepancy exact DP certification of all `30/30` published terms of $(f(q_n))_{n=1}^{30}$ (line 104), extended to $q_{60}=252$ ($f(252)=5$), plus universal Lean proofs of eq. (191), exact finite geometric/weighted sums, and double-sum inversion.
