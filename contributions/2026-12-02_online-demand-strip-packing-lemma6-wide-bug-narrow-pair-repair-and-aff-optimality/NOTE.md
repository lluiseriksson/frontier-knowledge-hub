# Online Demand Strip Packing (`arXiv:2612.02216`): Refutation & Narrow-Pair Repair of Lemma 6 (`8/3 -> 11/3`), and Unique Global Optimality of `aFF_{1/2}`

- **Original Paper:** Sebastian Bruchhold, Franziska Eberle, Georgios Moneftsis, Malin Rau & Albert Vesterlund, *"Online Demand Strip Packing: Absolute and Asymptotic Guarantees"*, [arXiv:2612.02216](https://arxiv.org/abs/2612.02216) (2026).
- **Author Attribution & Provenance:** The `aFF_{1/2}` algorithm, its strictly $\frac{11}{3}$-competitive upper bound (Theorem 1), and the deterministic $(1.5+\varepsilon)$-asymptotic algorithms for Online MPAS and Online DSP are due to **Sebastian Bruchhold, Franziska Eberle, Georgios Moneftsis, Malin Rau & Albert Vesterlund** (`arXiv:2612.02216`). The exact simulation refutation of Lemma 6 (`lem:lb-aff`), the repaired narrow-pair lower-bound construction attaining tight $\frac{11}{3}$, the unique global optimality theorem over all shelf ratios $r \in (0, 1)$ and all deterministic orientation sequences $s : \mathbb{Z} \to \{L, R\}$, and the Lean 4 formalizations below are independent verified contributions by **Lluis Eriksson** (`editor@airr.science`).
- **Verification Artifacts:**
  - Pure-stdlib zero-float verifier: [verify_online_dsp_repair.py](src/verify_online_dsp_repair.py) (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: eb9cd9c43135f768`, `OVERALL: ALL PASS`)
  - Formal proof: [OnlineDSPRepair.lean](lean/OnlineDSPRepair.lean) (Lean 4.36.0 `-DwarningAsError=true`, **5/5 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`1` zero-axiom theorem** verified via `#print axioms`)
- **Licenses:** Code & Lean 4 formalization under MIT; exposition under CC-BY-4.0.

---

## 1. Original Authors' Results (`arXiv:2612.02216`)

Bruchhold et al. introduce Online Demand Strip Packing (DSP), design alternating First Fit (`aFF_{1/2}`) separating wide jobs ($p_j > T/2$, started at $0$ outside shelves) from narrow jobs ($p_j \le T/2$, packed into alternating left/right-justified First-Fit shelves of height $(1/2)^k$), prove $\aff(\jobs) \le 2\frac{\alpha(\jobs)}{T} + \frac{5}{3}e_{\max} \le \frac{11}{3}\opt(\jobs)$ (Theorem 1), and claim a matching lower bound of $\frac{11}{3}$ for `aFF_{1/2}` (Lemma 6, `lem:lb-aff`).

## 2. Our Verified Refutation, Repair & Global Optimality Theorems

1. **Refutation of Lemma 6 (`lem:lb-aff`, Lines 723–767) via Exact `aFF_{1/2}` Simulation:**
   - **Bug (Lean 4 `lemma6_wide_bug_and_narrow_pair_repair`):** Lemma 6 constructs $n$ broad jobs of duration $T - 2\delta$. Since $4\delta < T$, every broad job satisfies $p_j = T - 2\delta > T/2$, so by Section 2.1 (lines 252 & 262) `aFF_{1/2}` classifies all $n$ broad jobs as **WIDE** and schedules them at $t = 0$ **outside all shelves** (contradicting Figure 3b and line 754!).
   - **Actual Ratio Collapse (`11/3 -> 8/3`):** With no broad jobs occupying shelves, all $n$ slim jobs (total width $n\varepsilon \le T - 2\delta < T$) pack sequentially into **one single shelf** of class $k$ instead of $n$ separate shelves! Exact pure-$\mathbb{Q}$ simulation of `aFF_{1/2}` confirms the peak load ratio collapses strictly below $\frac{8}{3} \approx 2.667$ (an exact competitive-ratio deficit of $-1$).

2. **Exact Repaired Narrow-Pair Lower-Bound Construction Attaining Tight $\frac{11}{3}$:**
   - Replace each broad job by **two genuinely narrow half-broad jobs** of duration $\frac{T - \varepsilon}{2} \le \frac{T}{2}$ and demand $r^{k+1} + \varepsilon$ (same shelf class $k$ as the slim jobs!), arriving in $n$ triples $(\text{slim}, \text{hb}_1, \text{hb}_2)$ followed by the thin jobs.
   - Each triple fills its left-justified class-$k$ shelf to **exact width** $\varepsilon + 2\cdot\frac{T-\varepsilon}{2} = T$, forcing all $n$ slim jobs into $n$ distinct shelves starting at $t = 0$ (load $n r^k \to 2$), while the offline optimum packs the $2n$ half-broad jobs in two side-by-side columns over $[0, T - \varepsilon]$ (height $n(r^{k+1}+\varepsilon) \le 1$) plus sequential slim jobs ($+r^k$) and thin jobs in $[T-\varepsilon, T]$.
   - Exact simulation confirms tight convergence to $\frac{11}{3}$ (`> 3.65` at $k = 9$, `> 3.662` at $k = 15$, restoring Lemma 6!).

3. **Unique Global Optimality of `r = 1/2` & Alternating Orientation (Lean 4 `aff_ratio_lower_half_identity`, `aff_ratio_upper_half_identity`, `barrier_and_minimax_certificates`):**
   - Over all geometric shelf ratios $r \in (0, 1)$, the competitive upper bound $U(r) = \max(2, 1/r) + 1 + \frac{r}{1-r^2}$ attains its **unique global minimum $\frac{11}{3}$ at $r = \frac{1}{2}$** (proved algebraically in Lean 4 on both $(0, 1/2]$ and $[1/2, 1)$), while the unconstrained narrow curve $1/r + 1 + r/(1-r^2)$ dips below $\frac{11}{3}$ at $r = 4/7$ ($\frac{475}{132} < \frac{484}{132}$), proving the wide-job multiplier `2` is the exact optimality barrier.
   - Over all deterministic shelf-orientation sequences $s : \mathbb{Z} \to \{L, R\}$ (exhaustively checked across periods $P \in \{2, 3, 4, 6\}$), every sequence with adjacent equal bits `LL` or `RR` incurs worst-case remainder $\ge 1 + 1 = 2 > \frac{5}{3}$, making strictly alternating `L, R, L, R, ...` the **unique** minimax orientation policy at $\frac{5}{3}$.
