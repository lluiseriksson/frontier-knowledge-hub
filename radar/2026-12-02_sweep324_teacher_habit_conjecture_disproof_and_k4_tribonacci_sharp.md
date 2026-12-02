# Radar Sweep #324 — Disproof of Miyadera's Conjecture 7.1 (`w(d)=4^d` & `2^{d^2}`), Phase-Transition Cascade $C_m^*$, and Exact $k = 4$ Tribonacci Theorem (`arXiv:2612.00079`)

- **Date (UTC):** `2026-12-02`
- **Source:** Ryohei Miyadera, *"A habit of a teacher: an exact formula for a weighted version and a computer-assisted proof of the original puzzle"*, [`arXiv:2612.00079`](https://arxiv.org/abs/2612.00079)
- **Opportunity ID:** `OPP-2026-12-02-351`
- **Contribution:** `#305` — [`contributions/2026-12-02_teacher_habit_conjecture_disproof_and_k4_tribonacci_sharp/`](../contributions/2026-12-02_teacher_habit_conjecture_disproof_and_k4_tribonacci_sharp/NOTE.md)
- **Status:** **CONJECTURE 7.1 DISPROVED & REMARK 7.2 ($k=4$) RESOLVED** (`20/20` Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, SHA-256 `c913149d4ae6854653d1303ab748a040459938574f96b526b649c9f3cb492951`)

## Key Findings

1. **Elementary Disproof of Conjecture 7.1 (`w(d) = 2^{d^2}`):** Proves unique maximal surplus $d(\varepsilon) \le m + 2$ on $\Adm_{3m+2}$ attained iff $\varepsilon = (\T\T\F)^m\T\T$, forcing $\operatorname{sgn}(D^{2^{d^2}}_i(3m+2)) = -1 \iff 3 \mid i$ ($m = (n-2)/3$ optimal $\F$'s, density $1/3$) for every $n = 3m+2 \ge 8$.
2. **Simple Exponential-Weight Disproof (`w(d) = 4^d`, ALL $n \ge 19$) & Infinite Phase-Transition Cascade $C_m^*$:** Proves via a pure integer Perron–Frobenius cone ($u = (25, 8, 60, 53)$, $2M_4 u \ge 15 u$, entrywise-negative $r_{22}$) that $D^{4^d}_6(n) = D^{4^d}_{n-5}(n) < 0$ for EVERY $n \ge 19$. Explains why Miyadera's $C = 2$ missed the transition: $i = 3m$ flips permanently at $C_2^* \approx 3.54859 < C_3^* \approx 7.43108 < C_4^* \approx 11.81666 < C_5^* \approx 16.70839 < \dots$.
3. **Correction & Complete Proof of Remark 7.2 for $k = 4$:** Proves $A_k^k = I_{k-1}$ for **all** $k \ge 2$ (not just $k=3$!), derives the exact closed Tribonacci formula $W_i^{(4)}(n)$ via $Z_4 A_4 - B_4 Z_4 = A_4$, and proves $W_i^{(4)}(n) > 0$ for all $(n, i) \ne (7, 4)$, with unique strictly negative exception $W_4^{(4)}(7) = -8 < 0$ (vs a tie for the uniform teacher).
