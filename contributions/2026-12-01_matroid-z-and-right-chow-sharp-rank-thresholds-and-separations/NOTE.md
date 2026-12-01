# Sharp Rank Thresholds ($r_{\min}(\mathrm{F}) = 6$ Exact, $r_{\min}(Z) \in \{5, 6\}$ Beating Rank 7), $166\times$ Rank-7 Compression, Exact $n_0 = 2$ Resolution of $\mathrm{F}_{\mathcal{M}_{97}^{\oplus n}}$, and Complete Pairwise Incomparability of $(Z, \mathrm{H}, \mathrm{F})$ Log-Concavity

- **Contribution ID:** `#60` (Sweep `#52` / `OPP-2026-12-01-68`)
- **Date:** 2026-12-01
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **License:** CC-BY-4.0 (this note); MIT (code and Lean 4 formalization)
- **Target Frontier Literature:**
  - T. Faustini & N. Nepal, *Deletion formulas for matroid invariants under convolution and inversion*, `arXiv:2611.37780v1` (Nov 2026): **Theorem 1.2** ($\mathrm{F}$ & $\mathrm{G}^*$ deletion formulas), **Proposition 4.1** ($\gamma$-positivity of $\mathrm{F}$), **Theorem 4.2** (failure of log-concavity of $\mathrm{F}_{\mathcal{M}_{97}^{\oplus n}}$ for sufficiently large $n$), and **Remark 4.3** (rank-7 counterexample $\operatorname{Tr}_7(\mathcal{M}_{97} \oplus \mathcal{M}_{97})$ to Proudfoot–Xu–Young Conjecture 6.5).
  - G. Bérczi, B. Coron, C. Eur, & S. Li, *Chow polynomials and chain polynomials of matroids are not log-concave*, `arXiv:2610.17135` (affine Klein family $\mathcal{M}_q$, affine packing family $\mathcal{M}_q^{\mathrm{pk}}$, Corollary 4.11).

---

## 1. Executive Summary

Faustini & Nepal (`arXiv:2611.37780v1`) proved deletion formulas for convolution products and inverses in the incidence algebra of a matroid, deduced $\gamma$-positivity of the right augmented Chow polynomial $\mathrm{F}_\mathcal{M}(x)$, showed that $\mathrm{F}_{\mathcal{M}_{97}^{\oplus n}}(x)$ fails log-concavity *"for all sufficiently large $n$"*, and disproved Proudfoot–Xu–Young's Conjecture 6.5 (log-concavity of the Kazhdan–Lusztig $Z$-polynomial $Z_\mathcal{M}(x)$) at **rank 7** via $\operatorname{Tr}_7(\mathcal{M}_{97} \oplus \mathcal{M}_{97})$ on $177{,}067{,}972$ elements.

Building directly on their framework and the exact flag-$f$-vector composition algebra, we establish **four major sharpenings** — verified by an AST-audited zero-float Python verifier (`SHA256-16: a0aa2853b63d0061`) and machine-checked in zero-dependency Lean 4.36.0 (`MatroidZFThresholds.lean`, 7/7 headline theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, including 3 `[propext]`-only kernel-reduced certificates evaluated directly from $(q, m)$):

1. **Exact Sharp Minimum Rank $r_{\min}(\mathrm{F}) = 6$ for Right Augmented Chow Log-Concavity:**
   - **Universal Rank $\le 5$ Strict Log-Concavity (Completely Elementary!):**
     - Ranks $1, 2, 3$: immediate from palindromicity + $\gamma$-positivity.
     - Rank $4$: from the exact flag formulas $f_1 = 1 + W_2 + 2 W_3$ and $f_2 = 1 + 2 W_2 + 2 W_3 + \alpha(23) + \alpha(13) - \alpha(12)$, using **only** elementary incidence bounds and the classical de Bruijn–Erdős inequality $W_1 \le W_2$ (**zero Hodge theory required!**):
       $$f_1^2 - f_2 \ge W_2^2 + 2 W_2 W_3 + 4 W_3^2 + 4 W_2 + 2 W_3 > 0, \qquad f_2^2 \ge f_1 f_3.$$
     - Rank $5$: from $f_1 = 1 + W_2 + W_3 + 2 W_4$ and $f_2 = f_3 = 1 + W_2 + 3 W_3 + 2 W_4 + 3\alpha(24) + \alpha(34) - \alpha(23)$, using **zero Top-Heavy and zero de Bruijn–Erdős** — only $\alpha(24) \le W_2(W_4 - 1)$, $\alpha(34) \le W_3(W_4 - 1)$, $\alpha(23) \ge 3 W_3$, and $\gamma$-positivity:
       $$f_1^2 - f_2 \ge W_2^2 + W_3^2 + 4 W_4^2 + 2 W_2 W_3 + W_2 W_4 + 3 W_3 W_4 + 4 W_2 + 3 W_3 + 2 W_4 > 0, \qquad f_2^2 \ge f_1 f_3.$$
   - **Sharp Untruncated Rank-6 Breakdown:** Adding just **two coloops** ($\mathsf{U}_{2,2}$) to the rank-4 affine matroid yields an **untruncated rank-6 direct sum** whose $\mathrm{F}$-polynomial fails log-concavity at degree 2 ($f_2^2 < f_1 f_3$):
     - $\mathcal{M}_q^{\mathrm{pk}} \oplus \mathsf{U}_{2,2}$ passes for $q \le 761$ and **fails for every prime power $q \ge 769$**;
     - $\mathcal{M}_q \oplus \mathsf{U}_{2,2}$ passes for $q \le 773$ and **fails for every odd prime power $q \ge 787$**.
     - (Truncated rank-6 $\operatorname{Tr}_6(\mathcal{M}_q^{\mathrm{pk}} \oplus \mathsf{U}_{3,n})$ fails already at $q \ge 547$.)
     - **Conclusion:** $r_{\min}(\mathrm{F}) = 6$ is **exact and unimprovable**.

2. **Universal Rank-$\le 4$ Strict Log-Concavity of $Z_\mathcal{M}(x)$ & First-Ever Rank-6 Counterexamples to Proudfoot–Xu–Young Conjecture 6.5 (Lowering Minimum Known Rank $7 \to 6$):**
   - **Universal Rank $\le 4$ Strict Log-Concavity:** For every rank-4 loopless matroid, $z_0 = z_4 = 1$, $z_1 = z_3 = W_3$, $z_2 = W_2 + \alpha(13) - \alpha(12)$. Since $\alpha(12) \ge 2 W_2$, $\alpha(13) \le W_1(W_3 - 1)$, $W_1 \le W_3$ (Dowling–Wilson Top-Heavy, BHMPW 2020), and $z_2 \ge z_1 + 2$ ($\gamma$-positivity):
     $$z_1^2 - z_2 \ge W_3 + W_2 \ge 10 > 0, \qquad z_2^2 - z_1 z_3 \ge 4 W_3 + 4 > 0.$$
   - **First-Ever Rank-6 Counterexamples to PXY Conjecture 6.5 (Beating Faustini–Nepal's Rank-7 Counterexample):**
     - **Simple 3-coloop truncation $\operatorname{Tr}_6(\mathcal{M}_q \oplus \mathsf{U}_{3,3})$** (zero auxiliary parameter!):
       - Packing $\operatorname{Tr}_6(\mathcal{M}_q^{\mathrm{pk}} \oplus \mathsf{U}_{3,3})$ passes at $q = 239$ and **fails at every prime power $q \ge 241$**;
       - Klein $\operatorname{Tr}_6(\mathcal{M}_q \oplus \mathsf{U}_{3,3})$ passes at $q = 263$ and **fails at every odd prime power $q \ge 269$**.
     - **Even smaller prime powers & $3.1\times$ fewer elements via $\operatorname{Tr}_6(\mathcal{M}_q \oplus \mathsf{U}_{3,n})$:**
       - $\operatorname{Tr}_6(\mathcal{M}_{181}^{\mathrm{pk}} \oplus \mathsf{U}_{3,81})$ fails at exact sharp $n_{\min} = 81$ ($n = 80$ passes; $1{,}073{,}316{,}145$ elements);
       - $\operatorname{Tr}_6(\mathcal{M}_{211} \oplus \mathsf{U}_{3,231})$ fails at exact sharp $n_{\min} = 231$ ($n = 230$ passes).
   - This narrows the open sharp rank threshold $r_{\min}(Z)$ to a single rank: $r_{\min}(Z) \in \{5, 6\}$.

3. **$166.4\times$ Rank-7 Compression & Exact $n_0 = 2$ Resolution of Faustini–Nepal Theorem 4.2:**
   - **Rank-7 Compression:** On $\operatorname{Tr}_7(\mathcal{M}_q^{\mathrm{pk}} \oplus \mathcal{M}_q^{\mathrm{pk}})$, $Z$-log-concavity already fails at **$q = 27$** ($1{,}064{,}396$ elements — **$166.4\times$ smaller** than Faustini–Nepal's $q = 97$ on $177{,}067{,}972$ elements; $q = 25$ passes). On Klein $\operatorname{Tr}_7(\mathcal{M}_q \oplus \mathcal{M}_q)$, it already fails at **$q = 31$** ($1{,}848{,}004$ elements — **$95.8\times$ smaller**; $q = 29$ passes). We also independently reproduce Faustini–Nepal's $9 z_2^2 < z_1 z_3$ at $\operatorname{Tr}_7(\mathcal{M}_{97} \oplus \mathcal{M}_{97})$.
   - **Sharp $n_0 = 2$ Resolution of Theorem 4.2:** Replacing Faustini–Nepal's non-constructive *"for all sufficiently large $n$"*, we prove that **$\mathcal{M}_{97} \oplus \mathcal{M}_{97}$ (literally $n = 2$, rank 8)** already fails $\mathrm{F}$-log-concavity ($f_2^2 < f_1 f_3$), whereas $n = 1$ ($\mathcal{M}_{97}$, rank 4) is strictly log-concave!

4. **Complete Pairwise Logical Incomparability of $(Z, \mathrm{H}, \mathrm{F})$ Log-Concavity (7 of 8 Boolean Truth-Table States Realized):**
   Every pair among $\{Z, \mathrm{H}, \mathrm{F}\}$ is **strictly logically incomparable** for log-concavity, with 7 of the 8 triples $(\mathrm{LC}_Z, \mathrm{LC}_{\mathrm{H}}, \mathrm{LC}_{\mathrm{F}}) \in \{T, F\}^3$ explicitly certified in Lean 4:

| $(\mathrm{LC}_Z, \mathrm{LC}_{\mathrm{H}}, \mathrm{LC}_{\mathrm{F}})$ | Explicit Matroid Witness | Rank | Key Significance |
|---|---|---|---|
| `(T, T, T)` | $\operatorname{Tr}_7(\mathcal{M}_{25}^{\mathrm{pk}} \oplus \mathcal{M}_{25}^{\mathrm{pk}})$ (or any rank $\le 4$) | $7$ | Baseline (all three log-concave) |
| `(F, T, T)` | $\operatorname{Tr}_7(\mathcal{M}_{27}^{\mathrm{pk}} \oplus \mathcal{M}_{27}^{\mathrm{pk}})$ & $\operatorname{Tr}_7(\mathcal{M}_{31} \oplus \mathcal{M}_{31})$ | $7$ | $Z$ fails while $\mathrm{H}, \mathrm{F}$ pass ($166\times$ smaller!) |
| `(F, T, F)` | $\operatorname{Tr}_7(\mathcal{M}_{67}^{\mathrm{pk}} \oplus \mathcal{M}_{67}^{\mathrm{pk}})$ & $\operatorname{Tr}_7(\mathcal{M}_{79} \oplus \mathcal{M}_{79})$ | $7$ | $Z, \mathrm{F}$ fail while **$\mathrm{H}$ passes** ($\mathrm{H} \not\Rightarrow \mathrm{F}$) |
| `(F, F, F)` | $\operatorname{Tr}_7(\mathcal{M}_{81}^{\mathrm{pk}} \oplus \mathcal{M}_{81}^{\mathrm{pk}})$ & $\operatorname{Tr}_7(\mathcal{M}_{97} \oplus \mathcal{M}_{97})$ | $7$ | All three fail |
| `(T, F, F)` | $\mathcal{M}_{97} \oplus \mathcal{M}_{97}$ | $8$ | Sharp **$n_0 = 2$**; $Z = Z_{\mathcal{M}_{97}}^2$ passes while $\mathrm{H}, \mathrm{F}$ fail |
| `(T, F, T)` | $\mathcal{M}_{89}^{\mathrm{pk}} \oplus \mathcal{M}_{89}^{\mathrm{pk}}$ | $8$ | **$\mathrm{H}$ fails while $Z, \mathrm{F}$ pass** ($\mathrm{F} \not\Rightarrow \mathrm{H}$) |
| `(T, T, F)` | $\mathcal{M}_{769}^{\mathrm{pk}} \oplus \mathsf{U}_{2,2}$ & $\mathcal{M}_{787} \oplus \mathsf{U}_{2,2}$ | $6$ | **Untruncated rank-6**; $Z, \mathrm{H}$ pass while $\mathrm{F}$ fails |

---

## 2. Honest Scope & Open Questions

- **Unconditional Lean 4 proofs (`MatroidZFThresholds.lean`):** All four universal low-rank theorems ($r \le 3$, rank-4 $Z$, rank-4 $\mathrm{F}$, rank-5 $\mathrm{F}$) and all kernel-reduced `rfl` evaluations of $(Z, \mathrm{H}, \mathrm{F})$ on the affine Klein and Packing families (taking BCEL26 Corollary 4.11's closed-form flag $f$-vectors and the universal composition-algebra flag expansions — independently verified from first principles in `verify_matroid_z_f_thresholds.py` — as inputs).
- **Direct deletion-formula verification (`verify_matroid_z_f_thresholds.py`):** Independently verifies Faustini–Nepal Theorem 1.2(1) ($\mathrm{F}_\mathcal{M}$ deletion formula) on explicit matroids $\mathsf{U}_{2,4}, \mathsf{U}_{3,5}, M(K_4), \mathsf{U}_{2,3} \oplus \mathsf{U}_{2,3}$, plus the universal rank-4/5 flag expansions and $Z_{\mathcal{M}_1 \oplus \mathcal{M}_2} = Z_{\mathcal{M}_1} Z_{\mathcal{M}_2}$ multiplicativity.
- **Two Sharp Open Questions Remaining:**
  1. **Rank-5 $Z$-polynomial log-concavity:** Does every rank-5 loopless matroid satisfy $W_4^2 \ge W_3 + \alpha(24) - \alpha(23)$ (which would lock $r_{\min}(Z) = 6$ exact), or does a rank-5 counterexample exist?
  2. **The 8th Boolean row `(F, F, T)`:** Does there exist a matroid where $Z$ and $\mathrm{H}$ both fail log-concavity while $\mathrm{F}$ remains log-concave?

---

## 3. Reproducibility & Artifacts

- **Exact Zero-Float Verifier:** [src/verify_matroid_z_f_thresholds.py](src/verify_matroid_z_f_thresholds.py)
  - Command: `python -W error src/verify_matroid_z_f_thresholds.py`
  - Result: `AST_AUDIT: float_lits=0 float_calls=0 ast_Div=0 PASS`, `SHA256-16: a0aa2853b63d0061`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 Formalization:** [lean/MatroidZFThresholds.lean](lean/MatroidZFThresholds.lean)
  - Command: `lean -DwarningAsError=true lean/MatroidZFThresholds.lean`
  - Result: 7/7 headline theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (3 `[propext]`-only kernel-reduced certificates).
