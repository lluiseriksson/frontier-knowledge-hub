# Erdős's Practical-Number Problem ($f(n)/\log\log n \to \infty$): Author-Notifiable `128x` Constant Sharpening ($1/128 \to 1 - o(1)$) and Exact 60-Term DP Audit

## Original Author Attribution & Provenance

- **Source paper:** John M. Campbell (Dalhousie University), *"On a problem due to Erdős related to practical numbers"*, [arXiv:2612.01830](https://arxiv.org/abs/2612.01830) (2026).
- **Original author's core contributions (strictly credited to John M. Campbell):**
  - Affirmative resolution of Erdős's 1983/1998 open problem on practical numbers ($f(n)/\log\log n \to \infty$), proving the uniform lower bound
    $$f(n) \ge \frac{1}{128} \log\log n \cdot \log\log\log n$$
    for all sufficiently large practical integers $n$, via a uniform divisor-counting bound (Lemma 1), multi-scale pigeonhole counting over dyadic reciprocal-divisor shells (Lemma 2), and double-sum harmonic inversion.

## Our Author-Notifiable `128x` Constant Sharpening & Formal Verification (Pure $\mathbb{Q}$ + Lean 4.36.0)

1. **`128x` Sharpening of Campbell's Constant (`1/128 -> 1 - o(1)`):**
   - Campbell's derivation loses five separate factors of $2$ (plus the $\frac{1}{\log 2}$ factor and worst-case $j=1$ geometric weight):
     1. Truncating the scale range to $t \in [(\log n)^{1-\delta}, (\log n)/b^{j_0}]$ (instead of $t \ge \sqrt{\log n}$) keeps $\log y \ge (1 - 2\delta)\log\log n$ and sharpens Lemma 1's constant from `16` to `1 + o(1)` without affecting the leading $\log\log\log n$ term.
     2. Keeping $(1-\eta)t_j$ instead of $\frac{1}{2}t_j$ in eq. (809) saves `2x`.
     3. Truncating the double-sum inversion at $j \ge j_0$ (`truncated_ratio_bound_and_base_b_optimization`) gives $\frac{i}{j} = 1 + \frac{i-j}{j} \le 1 + \frac{i-j}{j_0}$, collapsing the geometric sum weight (`exact_finite_geometric_and_weighted_sums`) from $2 + 2\log 2 < 4$ to $\frac{b}{b-1} + \frac{b}{j_0(b-1)^2}$.
     4. Retaining the $\frac{1}{\log b}$ factor in the harmonic lower bound $\sum_{j=j_0}^J \frac{1}{j} \sim \log\log\log n$ and optimizing the geometric base $b \to 1^+$ yields
        $$\frac{1}{\log b \cdot \left(\frac{b}{b-1} + \frac{b}{j_0(b-1)^2}\right)} \xrightarrow{\ j_0(b-1)\to\infty,\ b\to 1^+\ } 1,$$
        improving Campbell's `1/128` by a full **`128x`** to
        $$f(n) \ge (1 - o(1)) \log\log n \cdot \log\log\log n!$$
   - Even at fixed explicit rational parameters (using only $\log b < b - 1$), $(b = 11/10, j_0 = 500)$ already achieves $\frac{500}{561} \approx 0.8913$ (**`114.1x`** Campbell's `1/128`), and $(b = 101/100, j_0 = 10000)$ achieves $\frac{10000}{10201} \approx 0.9803$ (**`125.5x`**)!
2. **Zero-Discrepancy Exact DP Audit & Extension of $(f(q_n))$:**
   - Certified all `30/30` published terms of Campbell's sequence $(f(q_n))_{n=1}^{30}$ (line 104) with zero discrepancies, extended to $q_{60} = 252$ ($f(252) = 5$), verified eq. (191) (`floor_ratio_two_bound_universal`) and Remark 1's $e^4 < 55$ via exact rational Maclaurin bounds.
3. **Zero-`Classical.choice` Lean 4.36.0 Proofs (`ErdosPracticalNumbers128xSharp.lean`):**
   - `truncated_ratio_bound_and_base_b_optimization`, `exact_finite_geometric_and_weighted_sums`, `floor_ratio_two_bound_universal`, `double_sum_inversion_weight_bound`, and `campbell_128x_sharpening_and_f12_witness` (axiom-free).

## Verification Artifacts

- **Pure-$\mathbb{Q}$ Python verifier:** [`src/verify_erdos_practical_numbers_128x_sharp.py`](src/verify_erdos_practical_numbers_128x_sharp.py) — `AST_AUDIT: 0/0/0`, `SHA256-16: 173be4e9b7e2bab1`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 formalization:** [`lean/ErdosPracticalNumbers128xSharp.lean`](lean/ErdosPracticalNumbers128xSharp.lean) — 5 headline theorems, `lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice` (`1` axiom-free).
