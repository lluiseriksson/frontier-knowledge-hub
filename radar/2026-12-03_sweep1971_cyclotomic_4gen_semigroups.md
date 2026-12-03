# Sweep #1971 — Cyclotomic Numerical Semigroups with Four Minimal Generators (`arXiv:2611.41226`)

- **Date (UTC):** 2026-12-03T22:01:37Z
- **Contribution:** `#1915` (`contributions/2026-12-03_cyclotomic_4gen_semigroups/`)
- **Opportunity / Lemma IDs:** `OPP-2026-12-03-1994` / `LEM-2026-12-03-333315607`
- **Paper:** Yexu Xing, *Cyclotomic numerical semigroups with four minimal generators* (`arXiv:2611.41226`, `math.AC` / `math.NT`).
- **Verification:** Pure-stdlib zero-float exact Dijkstra & Newton power-sum Python across `2,392` symmetric semigroups (`2,584 ms`, `OVERALL: ALL PASS`, SHA-256 `dc5d9d505a8b399b3aa5e3cdae55a34515a9c4fa3ee567f97201e81647e926a9`) + **20/20** constructive Lean 4.36.0 theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Key Contributions:**
  1. **2.66x Frontier Extension of Xing's 5-Generator Open Question (`T17`):** Reproduced exact `746` (`690 + 56`, worst `114/175`) for $m \le 15, \max \le 32$ and extended exhaustively to $m \le 15, \max \le 40$: **`1,986` symmetric 5-generator non-CI semigroups** (`1,795` at $\Delta$ + `191` below $\Delta$, **`0` counterexamples**, worst first-hit ratio `150/220 = 15/22` on $\langle 10,15,37,38,39\rangle$).
  2. **Generalized $r$-Relation Obstruction & Exhaustive 4-Gen Dichotomy (`T1`–`T2`, `T14`, `T18`–`T19`):** Formalized $[t^\Delta]\log K = r - 1 \implies |s_\Delta(K)| = (r-1)\Delta > \Delta$ ($r \ge 3$), exact CI cancellation $-1+3-2=0$, and verified all `406` symmetric 4-generator semigroups ($m \le 14, \max \le 28$: `196` CI + `210` Bresinsky, 100% matching `Thm. 4.1`) plus all 3 paper examples.
