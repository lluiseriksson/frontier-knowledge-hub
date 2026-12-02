# Sweep #292 — Pinwheel Covering (3 Distinct Periods): Author-Notifiable Sharp Second Threshold `113/105` & `gcd(e, bhat)` Sharpening (`arXiv:2612.00099`)

- **Date (UTC):** 2026-12-02T10:20:49Z
- **Original author:** Aarav Jalan ([arXiv:2612.00099](https://arxiv.org/abs/2612.00099))
- **Contribution:** `contributions/2026-12-02_pinwheel-covering-three-periods-sharp-second-threshold-113-105-and-gcd-identity` (#272)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 66e5684961f941cb`; Lean 4.36.0 `6/6`, `0 Classical.choice`):**
  - **Author-notifiable Sharp Second Threshold / Stability Theorem (`delta_3^(2) = 113/105 = 1 + 8/105`):** proves universally (even for LP relaxations!) that Jalan's first exceptional kernel $K_1 = ([3;1],[5;3])$ cannot cover 7 consecutive slots, giving the sharp unschedulable family $([3;1],[5;3],[7z+1;z])$ approaching `113/105`; proves every 3-period instance excluding ONLY $(2,1,3)$ and $(3,2,4)$ with $D \ge 113/105$ is schedulable via sharpened $b \ge 13$ cutoff $(b-2)/(b(b-1)) \le 11/156 < 8/105$, sharpened $h \ge \gcd(e, \hat b)$ rounding-loss bound, two new $L=11$ periodic kernels `M_1=[7;3],[9;5]` (`RBABBABABAB`) and `M_2=[5;1],[9;7]` (`RBBBABBBBAB`), and explicit $L=12$ schedule `CABABCABABCB` for the sole isolated fold-failure `([5;2],[7;3],[12;3])`.
  - Independently verifies Tables 5.1–5.2, Proposition 5.1 $b=8..11$ bounds, Theorems 4.1–4.2, Theorem 6.1 period-25 word, $>500$ exact rounding-loss identities, and Conjecture 7.1's `139/120` lead.
