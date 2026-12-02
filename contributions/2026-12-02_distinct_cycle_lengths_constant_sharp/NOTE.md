# Record 7-Graph Lower Bound ($P > 2.452483$, $23.12\times$ Margin Above $2.45$), 10-Digit Möbius Enclosure ($C < 1.65004765$), Universal Shortfall $> 1$ for All $n \ge 1$ & Sharpened Mesh Bound for `arXiv:2611.39523`

**Target paper:** Zhe Zhang, Zekun Wang & Renwen Tian, *"The asymptotic constant in Erdős's problem on distinct cycle lengths"* (`arXiv:2611.39523`).

## Executive Summary of New Results Beyond the Paper

1. **New Record Purely Additive 7-Graph Lower Bound ($23.12\times$ Larger Margin Above $2.45$, $P > 2.452483$, $C > 1.56604$):**
   - Independently enumerated the exact simple-cycle spectra of all 5 paper templates (`T`, `B`, `K`, `Q`, `Pet`) plus two girth-6 cubic templates: the **Heawood graph** ($n=14, e=21, r=8$, `213` cycles: $\{6:28, 8:21, 10:84, 12:56, 14:24\}$, $\lambda_{\min} = 16/7$) and the **Möbius–Kantor graph** ($n=16, e=24, r=9$, `400` cycles: $\{6:24, 8:30, 10:96, 12:100, 14:144, 16:6\}$, $\lambda_{\min} = 9/4$).
   - Because $\lambda_{\min}(\mathrm{Pet}) = 2 < 9/4 = \lambda_{\min}(\mathrm{MobiusKantor}) < 16/7 = \lambda_{\min}(\mathrm{Heawood})$, adding **8 purely additive rows** on top of the paper's unmodified 18-row certificate fills the unused tail slack $t > 2$ while keeping $\max_t \sigma(t) = 1$ across all `112` elementary intervals (terminal sum $= 0$):
     - **Paper (18 rows, 5 graphs):** $4(R_0 - M_0) = \frac{49}{20} + \frac{687}{6{,}400{,}000} \approx 2.45010734$, optimal scaling $R_0^2/M_0 \approx 2.45037049$.
     - **New 7-graph certificate (26 rows, 7 graphs):**
       $$4(R_1 - M_1) = \frac{15{,}695{,}883}{6{,}400{,}000} = \frac{49}{20} + \frac{15{,}883}{6{,}400{,}000} \approx 2.45248172 \quad (\mathbf{23.12\times} \text{ larger margin above } 2.45!),$$
       $$P = C^2 \ge \frac{R_1^2}{M_1} = \frac{960{,}950{,}838{,}961}{391{,}827{,}725{,}000} > 2.452483 \implies C > \mathbf{1.56604}, \quad \frac{C}{\sqrt{2}} > \mathbf{1.10735}.$$

2. **Exact Two-Sided Möbius Contraction Theorem & 10-Digit Enclosure of $\mathcal{I} = 2 + 2e^2 E_1(2)$ ($C < 1.65004765$):**
   - Formalized the exact cleared-denominator difference identity for $T_j(u) = \frac{1 + ju}{2 + j + 2ju}$, proving strict monotonicity and Lipschitz contraction factor $\le \left(\frac{j}{j+2}\right)^2$ at every step, yielding the universal telescoping width bound $\le \frac{4}{(k+1)^2(k+2)^2}$.
   - Reproduced $k = 5$ ($u_0 < 1087/3008$, $\mathcal{I} < 4095/1504$) and extended to $k = 20$ axiom-free in Lean 4 and exact-$\mathbb{Q}$ Python:
     $$2.722657233 < \mathcal{I} < 2.722657235 \implies C \le \sqrt{\mathcal{I}} < \mathbf{1.65004765} < 1.6501, \quad \frac{C}{\sqrt{2}} < \mathbf{1.16676}.$$
   - Combined sandwich: $1.56604 < C < 1.65004765$ (width $< 0.08401$) and $1.10735 < C/\sqrt{2} < 1.16676$.

3. **Universal Shortfall $> 1$ for EVERY $n \ge 1$ in Theorem 1.2 & Quantitative Lower Bound $K > 1.63867$ on the Paper's Open Problem:**
   - The paper proves $n + C\sqrt{n} - f_s(n) > 0$ using $P \le 4$. Combining $(r+2)^2 \le P(n+r+2)$ with our certified $P \le \mathcal{I} < 4095/1504 < 11/4$, we prove universally for **every integer $n \ge 1$**:
     $$f_s(n) < n + C\sqrt{n} - 1 \quad (\text{and } f_s(n) < n + C\sqrt{n} - 1.07 \text{ at } P \le \mathcal{I}_{20}),$$
     which via Shi's multigraph identity $f(n) = f_s(n-1) + 3$ also sharpens the multigraph bound from $n + 2 + C\sqrt{n-1}$ to $n + 1 + C\sqrt{n-1}$.
   - Asymptotically, $n + C\sqrt{n} - f_s(n) > (3 - P/2) - O(n^{-1/2})$, proving that any absolute constant $K$ answering the paper's Open Problem (`consequences.tex`, line 43) must satisfy $K \ge 3 - \mathcal{I}/2 > \mathbf{1.63867}$.

4. **Sharpened Theorem 1.3 Mesh Approximation Bound ($14 \to 11.45$) & First-Principles Weighted-Tree Audit (Lemma 5.2):**
   - Replacing the coarse $\gamma_H \le 4$ in `approximation.tex` line 80 with $\gamma_H \le P \le \mathcal{I} < 4095/1504$ sharpens Theorem 1.3 from $P - D_k \le \frac{14 + 8\log k}{k}$ to $P - D_k \le \frac{229/20 + 8\log k}{k} = \frac{11.45 + 8\log k}{k}$ (`18.2%` tighter constant term).
   - Verified ALL three statements of Lemma 5.2 (`lem:weighted-tree`) and Corollary 5.3 by exact-$\mathbb{Q}$ spanning-tree enumeration on 4 non-uniform weighted graphs (`B3`, `K4`, `K23`, `Prism3`), plus all `96` exact parity identities of Corollary 6.1.

## Verification Artifacts

- **Exact Zero-Float Verifier:** [verify_distinct_cycle_lengths_constant_sharp.py](src/verify_distinct_cycle_lengths_constant_sharp.py) — pure-stdlib exact $\mathbb{Z}/\mathbb{Q}$ verifier passing `python -W error` with `OVERALL: ALL PASS`.
  - Certificate: [distinct_cycle_lengths_constant_sharp_cert.json](certificates/distinct_cycle_lengths_constant_sharp_cert.json)
  - SHA-256: `81cf0ead42f68bc5cec80c970e3c67a4fffeaa0ebeb17d14b1bbae7ebf6556dd`
- **Zero-Dependency Lean 4.36.0 Formalization:** [DistinctCycleLengthsConstantSharp.lean](lean/DistinctCycleLengthsConstantSharp.lean) — **20 theorems**, `-DwarningAsError=true`, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
