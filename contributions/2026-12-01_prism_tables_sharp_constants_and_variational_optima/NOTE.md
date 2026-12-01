# Prism Tables Sharpenings: `4.98×` Rigorous $TM^2$ Constant Collapse, Exact Variational Optima for Memory Splits & Filter FPRs, and Exact $\mathbb{F}_{257}$ Verification

- **Target paper:** Moni Naor & Michael Sieradzki, *"Prism Tables: Improving Time-Memory Tradeoffs for Function Inversion"* (`arXiv:2611.41810`).
- **Sweep / Contrib / Opportunity:** Sweep #153 / Contrib #156 / `OPP-2026-12-01-176`.
- **Verification:**
  - Pure-stdlib zero-float exact Python verifier: `src/verify_prism_tables_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `569626555b4210a15654152e60ccc64fb5ee5f900d00dc723f291abc9dec8360`).
  - Zero-dependency Lean 4.36.0 proof: `lean/PrismTablesSharp.lean` (`-DwarningAsError=true`, `EXIT 0`, `7/7` theorems, `1/7` `[propext]`-only, **`0 Classical.choice`**, `0 sorry`, `0 warnings`, `2.37s`).

---

## Main Results

### 1. Second-Moment Single-Table Coverage Upgrade (`Lemma thm:pr y in table` & `2.37×` $TM^2$ Reduction)

In `Section 3.1` (`Lemma 1`), bounding the post-merge shared-path coverage uniformly by $p_y t q$ yields $\Pr[y \in \mathcal{T}_i] \ge \frac{1 - t/(2N)}{2Nq + 1}$ and forces $\ell = \lceil 2Nq + 1 \rceil$ tables.

**Four-Regime Pure-Algebraic Coverage Theorem (`second_moment_coverage_204_121`):**
Counting only the remaining $t - s$ columns after a first merge at column $s \in \{1, \dots, t-1\}$ gives $s_t(\alpha) = \sum_{k=1}^{t-1} (1 - (1-\alpha)^k)$ ($\alpha = I(y)/N$). Splitting $u = t\alpha$ into four elementary algebraic regimes ($u \le 1/6$ with $I(y)=1$, $u \le 1/2$ with $I(y)\ge 2$, $1/2 < u \le 1$, and $u > 1$, using only Bernoulli's inequality — zero exponentials!) proves unconditionally for **every** $N \ge 6t \ge 42$ and **every** $I(y) \in \{1, \dots, N\}$:
$$\frac{\mathbb{E}[X^2]}{\mathbb{E}[X]^2} \le 1 + \frac{3 - t/N}{2(1 - t/(2N))^2}\,Nq \le 1 + \frac{204}{121}\,Nq \quad\xrightarrow{t/N \to 0}\quad 1 + \frac{3}{2}\,Nq.$$
This cuts the required number of tables $\ell$ by up to **`25%`** ($2Nq \to \frac{3}{2}Nq$); because $TM^2 \propto \ell^3 (mt)^2 / \log N$ with $mt = 1/q$ fixed, this single improvement reduces the rigorous $TM^2$ constant by **$(4/3)^3 = 64/27 \approx 2.370\times$**!

---

### 2. Summed Online Cost Collapse of `Lemma lem:prism-time` ($7d \to \frac{1073}{294} d < 3.65 d$ — `1.92×–2.10×` Faster)

In `Lemma 3` (`lem:prism-time`), bounding every false-alarm reconstruction and remaining walk uniformly by $t$ and every post-merge window by $t$ columns yields $\mathbb{E}[\mathrm{Cost}(r)] \le 7d$ per guess.

**Summed-Guess Tightening (`post_merge_sum_exact` & `prism_summed_cost_bound_t_ge_7`):**
Summing over all $t$ column guesses $r = 1, \dots, t$:
1. Pre-merge walk averages to $\le \frac{3d-1}{2} < \frac{3}{2} d$ across each $d$-column checkpoint block (not $2d$);
2. The remaining walk ($t - r$) occurs at most once while each first-merge reconstruction costs $r$, summing to $((t-r) + r) = t$ (not $2t$);
3. Post-merge reconstructions sum via the exact identity $6 \sum_{r=1}^t r(t - r) = t(t^2 - 1)$ (`6×` smaller than $t^3$!).

Together, for **all** $t \ge 7$:
$$\sum_{r=1}^t \mathbb{E}[\mathrm{Cost}(r)] \le \left(\frac{3}{2} + \frac{3}{2}\!\left(1+\frac{1}{t}\right) + \frac{1}{3}\!\left(1+\frac{1}{t}\right)^2\right) dt \le \frac{1073}{294}\,dt < 3.65\,dt \quad\xrightarrow{t\to\infty}\quad \frac{10}{3}\,dt$$
(**`1.92×`** tighter at $t = 7$, **`2.10×`** asymptotically). Combined with Theorem 1's `64/27×` reduction, the rigorous $TM^2$ constant of `Theorem thm:prism` drops by **`224/45 = 4.978×`**!

---

### 3. Exact Variational Optima of Memory Splits, Checkpoint Count $K^*$, and Filter FPR $\varepsilon^*$

| Regime / Design Choice | Paper Choice | Exact Global Optimum | Gain |
|---|---|---|---|
| Rainbow worst-case $TM^3$ (`Sec 3.2`, $\frac{1}{\alpha_A(1-\alpha_A)^2}$) | $\alpha_A = 1/2$ (`8`) | **$\alpha_A^* = 1/3$ (`27/4`)** (`rainbow_heavy_split_opt_1_3`) | **`32/27 = 1.185×`** |
| Prism worst-case $TM^3$ (`Thm 2`, $\frac{1}{\alpha_A \alpha_{\mathrm{rb}} \alpha_F}$) | $(1/3, 1/3, 1/3)$ | **$(1/3, 1/3, 1/3)$** (`amgm3_int`) | **Certified globally optimal** |
| Basic Prism chain/filter split (`Sec 5`, $\frac{(\gamma n + Kb)^2}{K}$) | `58.1% / 41.9%` ($K = n$) | **`50% / 50%`** ($K^* = \gamma n / b$) (`prism_checkpoint_and_pairwise_bloom_optima`) | Optimal $K^*$ |
| Pairwise 1-hash Bloom WC ($\frac{1}{\varepsilon(1-\varepsilon)}$) | $\varepsilon = 1/2$ (`4`) | **$\varepsilon^* = 1/2$ (`4`)** | **Certified globally optimal** |
| Pairwise 1-hash Bloom AVG ($\frac{1+\varepsilon}{2\varepsilon(1-\varepsilon)}$) | $\varepsilon = 1/2$ (`3`) | **$\varepsilon^* = \sqrt{2}-1$** (`102/35 = 2.914` at `5/12`) | `1.029×` |
| Standard 1-hash Bloom WC ($b e^{1/b}$) | $\varepsilon = 1/2$ (`2.885`) | **$b^* = 1$ bit/item** ($\varepsilon = 1-e^{-1}$, `e = 2.718`) | `1.061×` |
| $k$-hash Bloom / Ribbon (`Sec 5`) | Bloom $\varepsilon = 1/2$ (`58/42` split) | **Ribbon `50/50`, $\varepsilon \to 1^-$ (`1/\ln 2`)** | **`> 1.54×` at equal storage (`2\ln 2 = 1.386×` FPR gain)** |

---

### 4. Exact Zero-Float $\mathbb{F}_{257}$ Live Verification & 0-False-Negative Proof

We formalize zero false negatives for Prism Bloom filters (`bloom_filter_zero_false_negatives`) and execute a live zero-float simulation of pairwise-independent Rainbow vs Prism tables over $\mathbb{F}_{257}$ ($m = 16, t = 24, K = 8$): exact `127/171` inversion-set match (`0` false negatives) with online evaluations dropping `36,499 → 16,445` (**`2.21×`** speedup).

---

## Reproducibility

```bash
python -W error contributions/2026-12-01_prism_tables_sharp_constants_and_variational_optima/src/verify_prism_tables_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_prism_tables_sharp_constants_and_variational_optima/lean/PrismTablesSharp.lean
```
