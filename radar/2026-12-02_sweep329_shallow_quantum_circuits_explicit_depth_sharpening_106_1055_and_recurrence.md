# Sweep #329 — Shallow Quantum Circuits with Fanout: Constructive Sharpening of Remark 4.4 (T-Depth 122->106, Fanout Depth h_* 5042->1055, -79.1%) & Exact Closed-Form Incidence Recurrence (`arXiv:2612.02413`)

- **Date (UTC):** 2026-12-02T14:08:38Z
- **Original author(s):** Marten Folkertsma & Florian Speelman ([arXiv:2612.02413](https://arxiv.org/abs/2612.02413))
- **Contribution:** `contributions/2026-12-02_shallow-quantum-circuits-explicit-depth-sharpening-106-1055-and-closed-form-recurrence` (#310)
- **Verification:** Python `0/0/0` (`560144e8dcd1445f`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free + `1` `[propext]`-only)
- **Key verified results:**
  - **Constructive Sharpening of Remark `rem:explicit-depth` (`T`-Depth `122 -> 106`, `-13.1%`; Fanout Depth `h_*`: `5042 -> 1055`, `-79.1%`):** combines (i) exhaustively verified depth-2 `7:3` symmetric counter (`128/128`) reducing `1023 -> 2` in 15 AND-layers (`32 -> 30`); (ii) exhaustively verified depth-4 10-bit parallel-prefix adder (`262,144/262,144` pairs) with output-direct Layer 4 (`10 -> 7`); (iii) output-direct one-hot Layer 4 (`8 -> 7`); (iv) exact fixed-point contraction of $m' = \lceil m/2 \rceil + 1$ to $m_J \le 3$ blocks (`8 -> 6`); and (v) separating the 3 global Bravyi–Maslov Cliffords ($\le 39$) from 104 local/fanout Clifford slots ($\le 8$ conservative): $106 + 3 \cdot 39 + 104 \cdot 8 = 1055$.
  - **Universal Exact Closed-Form Solution of Lemma `lem:count` Recurrence (Lean 4):** proves $a_j = K^{(4^j-1)/3} a_0^{4^j}$ and $L_j = L_0 K^{(5 \cdot 4^j - 6j - 5)/9} a_0^{5(4^j-1)/3}$ for ALL $j \ge 0$.
  - **Exact Catalyst Parity-Splitting & $\mathbb{Z}_N$ Shift Involution Certification (`lem:catalyst`):** proves $B(A_+(j)) \equiv j+1$, $B(A_-(j)) \equiv j-1 \pmod N$ for all $N \ge 2, j < N$ in Lean 4.
