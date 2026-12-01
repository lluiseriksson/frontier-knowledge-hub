# Frontier Radar #90 — Implications of Sub-Exponential Counting for Quantum Advantage (`arXiv:2611.41566`)

- **Date:** 2026-12-01
- **Source:** [`arXiv:2611.41566`](https://arxiv.org/abs/2611.41566) (Konstantinos Meichanetzidis, Tuomas Laakkonen, Richie Yeung, Marcello Benedetti, & Harry Buhrman, *"Implications of Sub-Exponential Counting for Quantum Advantage"*)
- **Contribution Built:** [`contributions/2026-12-01_subexp-counting-quantum-rank-collapse-stabilizer-barrier-and-cnf/NOTE.md`](../contributions/2026-12-01_subexp-counting-quantum-rank-collapse-stabilizer-barrier-and-cnf/NOTE.md) (**Contribution #103**, `OPP-2026-12-01-111`)
- **Domain:** Quantum Complexity / Fine-Grained Complexity / `#SAT` & Tensor Networks
- **Anti-Overlap Status:** Zero overlap with Erdős #86 (`HypercubeC4` on `pc-main`), Yang–Mills (`lenovo-ym`), or Sweeps #1–#89.

---

## Core Findings & Four Unconditional Theorems

1. **Multiplicative-Rank Collapse of Proposition 5 ($O(N^{s-1}) \to O(M \cdot N^\rho)$) + Antipodal Sign Collapse:**
   - Factoring out per-gate scalars $\gamma_i$ and decomposing $\Gamma_0 \cong \mathbb{Z}^\rho \times (\mathbb{Z}/M\mathbb{Z})$ collapses Proposition 5's query count from $\binom{N+s-1}{s-1}$ down to $O(M \cdot N^\rho)$ (at $N=100$: Clifford+T $9.66\times 10^7 \to 8$; $V$-basis+Clifford $3.52\times 10^{11} \to 404$; Clifford+T+$R_y(\theta)$ $3.52\times 10^{11} \to 808$; Clifford+T+$V$-basis $4.73\times 10^{14} \to 808$), verified identically on a 6-layer exact $\mathbb{Q}(\zeta_8)$ circuit.
2. **Exact Stabilizer-State 3-CNF Counting Barrier & Correction of Section 5's $\Omega(t^2)$ Claim:**
   - Corrects Section 5's $\Omega(t^2)$ stabilizer gate-synthesis overstatement to the exact Patel–Markov–Hayes / Aaronson–Gottesman bound $\Theta(t^2/\log t)$, while proving unconditionally via $N_{\mathrm{stab}}(t) \ge \frac{3}{2}\cdot 2^{t(t+3)/2}$ ($> 2\cdot 2^{t(t+3)/2}$ for $t \ge 3$) that NO sparse 3-CNF encoding (circuit or direct quadratic-form) can use $v = o(t^2/\log t)$ variables!
3. **Complete Exact $(c, \beta)$ Quantum-Advantage Crossover Phase Diagram:**
   - Derives exact critical thresholds for $T_{\#\mathrm{3-SAT}}(v) = \exp(O(v^c(\log v)^\beta))$ across all 9 benchmark tasks (Shor $c < 1/2$ vs $2^n$ / $c < 1/6$ vs GNFS; Practical Shor $1/9$; Regev $2/3$ / $2/9$; Optimal T-count $1/2$; 1D/3D Hamiltonians $1 / 3/5$) and sharpens Section 4 line 422 by proving Direct Factoring-to-SAT **strictly beats GNFS already at $c = 1/3, \beta = 0$** (by $(\log n)^{1/3}$ in the exponent).
4. **Exact Adder-Tree Closed Form, 3:2 Compressor Halving, & Exponential $8^d \to 14d - 13$ Lemma 3 CNF Compression:**
   - Proves exact $A(2^L) = 2N - \log_2 N - 2$ for Appendix C's balanced adder tree, $2\times$ reduction to $\le N - 1$ cells via 3:2 compressors ($N - s_2(N)$ carries), and parsimonious $d$-bit mod-$2^d$ ripple-adder 3-CNF slashing Lemma 3's per-gate truth table from $8^d$ rows to $14d - 13$ clauses ($512 \to 29$ for Clifford+T; $4096 \to 43$ at $d = 4$).

## Verification

- **Python Exact $\mathbb{Z}/\mathbb{Q}$:** `verify_subexp_counting_quantum_sharp.py` — `OVERALL: ALL PASS`, SHA-256 `492e57a7624edc2e661ac9b57ff578059b792918240c1a691c1aca5656e23a3e`.
- **Lean 4.36.0:** `SubexpCountingQuantumSharp.lean` — `10/10` theorems, `-DwarningAsError=true`, `EXIT 0` (`2.85s`), `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`1` literally 0-axiom, `1` `[propext]`-only across all 584 triples, `8` `[propext, Quot.sound]`).
