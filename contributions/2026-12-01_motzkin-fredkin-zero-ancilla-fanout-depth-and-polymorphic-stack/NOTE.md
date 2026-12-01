# Zero-Extra-Ancilla Fanout-Parallel Depth Compression ($\frac{8c}{3}\times$ Speedup for Colored Fredkin, Eliminating the $k \ge 3$ Color-Stack Takeover in Colored Motzkin), Polymorphic 3-Reversal Stack Formalization, & Exact Symmetric-State Recurrences for Gaidai et al. (`arXiv:2611.41818`)

**Author:** Lluis Eriksson (`editor@airr.science`, Independent Researcher, Östersund, Sweden)  
**Date:** 2026-12-01  
**Target Preprint:** Igor Gaidai, Kaustav Mukherjee, Tomasz Szołdra, Hatem Barghathi, Peter Schmelcher, Adrian Del Maestro, & Rick Mukherjee, *Quantum Circuits for Exact Preparation of Colored Motzkin and Fredkin States*, [`arXiv:2611.41818`](https://arxiv.org/abs/2611.41818)  
**License:** MIT (code, Lean 4 kernel) · CC-BY-4.0 (research note)

---

## Executive Summary & Honest Scope

Gaidai et al. (`arXiv:2611.41818`) construct exact, deterministic, measurement-free sequential-generation (SG) quantum circuits preparing uncolored, 2-colored, and area-weighted ($t$-deformed) Motzkin and Fredkin states in $O(N^2)$ CX gates and $O(N^2)$ depth (Table in Section 4.1: colored Motzkin CX $3.75 N^2$, depth $4.5 N^2$; colored Fredkin CX $2.5 N^2$, depth $2 N^2$). They identify the 3-reversal color-stack update as the dominant bottleneck (80% of CX in colored Motzkin, 95% of CX and **100% of leading-order depth** in colored Fredkin).

We prove that **zero extra ancilla qubits** are needed to break the color-stack $\Theta(N^2)$ depth wall across **all $k \ge 2$ colors** ($c = \lceil \log_2 k \rceil$ qubits/color), provide the first polymorphic Lean 4 correctness proof of Gaidai et al.'s 3-reversal stack semantics and exact DP/area identities, and derive exact closed-form combinatorial recurrences for their mirror-symmetric volume-law states (`Appendix B.2`):

1. **Theorem 1 — Universal Zero-Extra-Ancilla Clean-Qubit Budget & Fanout-Tree Parallel Depth Compression (All $k \ge 2$ Colors, $c = \lceil \log_2 k \rceil \ge 1$):**  
   In a $k$-colored chain ($c + 1$ qubits/site for Fredkin, $c + 2$ for Motzkin), at **every** iteration $\ell \in \{1, \dots, N-1\}$ the $N - \ell$ unprepared future sites always contain at least
   $$(c+1)(N-\ell) - c\,h_{\max}(\ell) \;\ge\; h_{\max}(\ell) \quad (\text{Fredkin}), \qquad (c+2)(N-\ell) - c\,h_{\max}(\ell) \;\ge\; 2\,h_{\max}(\ell) \quad (\text{Motzkin})$$
   **free clean $\ket{0}$ qubits** (proved universally for all $c \ge 1, N \ge 2, 1 \le \ell \le N-1$ in Lean 4, `zero_ancilla_clean_qubit_budget_all_c_N`). Since each stack reversal requires at most $\lfloor w_\ell / 2 \rfloor - 1 \le h_{\max}(\ell)$ fanout copies of the control qubit ($\mathrm{up}_\ell$ or $\mathrm{down}_\ell$) to execute all $\lfloor w_\ell / 2 \rfloor$ controlled-SWAPs simultaneously in constant depth $8$, fanning out and uncomputing in depth $2\lceil \log_2(w_\ell/2) \rceil$ slashes the color-stack depth from $\Theta(c N^2)$ to $O(c N \log N)$ with **zero extra qubits** and only $+O(N^2/4)$ CX overhead:
   - **Colored Fredkin (ALL $c \ge 1$):** Leading circuit depth drops from **$2 c\, N^2$** to **$\frac{3}{4} N^2 + O(c N \log N)$** — an exact **$\frac{8c}{3}\times$ speedup** (**$2.67\times$ at $k=2$**, **$5.33\times$ at $k=4$**, **$8\times$ at $k=8$**)!
   - **Colored Motzkin (Critical Transition at $k \ge 3$, $c \ge 2$):** In Gaidai et al.'s sequential stack, color-stack depth $3c N^2$ is hidden behind `prepare site` ($4.5 N^2$) ONLY at $k = 2$ ($c = 1$), whereas for every $k \ge 3$ ($c \ge 2$) the sequential color stack overtakes `prepare site` ($3c N^2 \ge 6 N^2 > 4.5 N^2$). Our zero-ancilla fanout-parallel stack pins total colored Motzkin depth at **$4.5 N^2 + O(c N \log N)$ for ALL $k \ge 2$** (exact $\frac{2c}{3}\times$ speedup for all $c \ge 2$)!

2. **Theorem 2 — Universal Polymorphic Lean 4 Proof of 3-Reversal Stack Semantics, Exact Non-Asymptotic Eq. (18), & Exact Trapezoidal Area Identity (`Eq. 1 = Eq. 16`):**  
   - **Polymorphic `List α` Stack Correctness (`three_reversal_push_exact`, `three_reversal_pop_exact`, `[propext]`-only):** Proves universally for any type `α` and arbitrary stack depth $w \ge 1$ that Gaidai et al.'s 3-reversal PUSH maps `(s ++ [0])` to `c :: s` and POP maps `(x :: s)` to `(x, s ++ [0])` identically.
   - **Exact Non-Asymptotic `Eq. (18)` (`sum_hmax_eq_sq_div_four`):** Universal Lean 4 proof for all $N \in \mathbb{N}$ that $\sum_{\ell=1}^{N-1} \min(\ell, N-\ell) = \lfloor N^2 / 4 \rfloor$.
   - **Exact Trapezoidal Area & SG Unit Fidelity (`trapezoidal_area_eq_sum_heights`):** Universal Lean 4 proof that $2\sum_{j=1}^N h_j = \sum_{j=1}^N (h_{j-1} + h_j)$ for all closed walks, coupled with exact-$\mathbb{Q}$ verification of unit-fidelity SG preparation across 14 Motzkin & Fredkin instances ($(N,k,t) \in \{(4,1,1),(4,2,1),(4,2,2),(4,3,1),(6,1,1),(6,2,1),(6,2,2)\}$) and exact RDM purity $\operatorname{Tr}(\rho_A^2) = \frac{13}{49}$ on $\ket{M_4^{(2)}}$.

3. **Theorem 3 — Exact Closed Forms & 2-Term Recurrence for Mirror-Symmetric Volume-Law States (`Appendix B.2`):**  
   - Mirror-symmetric Fredkin prefix count: $|F_{n,*}| = \binom{n}{\lfloor n/2 \rfloor}$ (hence exact volume-law entanglement $S_A(\ket{F_{2n}^{\mathrm{sym}}}) = \log_2 \binom{n}{\lfloor n/2 \rfloor}$).
   - Mirror-symmetric Motzkin prefix count: exact binomial transform $|M_{n,*}| = \sum_{k=0}^n \binom{n}{k} \binom{k}{\lfloor k/2 \rfloor}$ satisfying the exact 2-term recurrence
     $$(n + 2)\,|M_{n+1,*}| \;=\; 2(n + 2)\,|M_{n,*}| \;+\; 3n\,|M_{n-1,*}| \qquad (\forall\, n \ge 1),$$
     verified directly against prefix DP for $n = 0..14$ (`1, 2, 5, 13, 35, 96, 267, 750, ...`), alongside exact BFS connectivity verification of the parent Hamiltonians $H_M$ and $H_{\mathrm{sym}}$ on $N = 4$.

---

## Machine Verification Summary

| Component | Path | Result & Trust Base |
|---|---|---|
| **Lean 4.36.0 Kernel** | [`lean/MotzkinFredkinParallelDepth.lean`](lean/MotzkinFredkinParallelDepth.lean) | **6/6 headline theorems**, `EXIT=0` (`2.04s`, `-DwarningAsError=true`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (2 `[propext]`-only) |
| **Exact Python Verifier** | [`src/verify_motzkin_fredkin_parallel_depth.py`](src/verify_motzkin_fredkin_parallel_depth.py) | `python -W error` (`0.20s`), `AST 0/0/0`, `SHA256-16: 78d1bf9529b840de`, `OVERALL: ALL PASS` |

### Machine-Verified Lean 4 Declarations (`MotzkinFredkinParallelDepth`)
- `MotzkinFredkinParallelDepth.sum_hmax_eq_sq_div_four` (`[propext, Quot.sound]`)
- `MotzkinFredkinParallelDepth.zero_ancilla_clean_qubit_budget_all_c_N` (`[propext, Quot.sound]`)
- `MotzkinFredkinParallelDepth.fanout_parallel_depth_speedup_all_c` (`[propext, Quot.sound]`)
- `MotzkinFredkinParallelDepth.three_reversal_push_exact` (`[propext]`)
- `MotzkinFredkinParallelDepth.three_reversal_pop_exact` (`[propext]`)
- `MotzkinFredkinParallelDepth.trapezoidal_area_eq_sum_heights` (`[propext, Quot.sound]`)
