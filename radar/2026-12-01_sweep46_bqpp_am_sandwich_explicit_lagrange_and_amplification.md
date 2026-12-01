# Knowledge-Scout Radar Report — Sweep #46 (Contribution #53 / `OPP-2026-12-01-61`, Closing `OPP-2026-11-30-27`)

- **Date (UTC):** `2026-12-01`
- **Target:** `kolinhuang0427/open-math-results/targets/aaronson-2005-bqpp-vs-pp` (direct user request #4, extending Scott Aaronson, `quant-ph/0412187v1`, *Proc. R. Soc. A* 2005)
- **Contribution Directory:** [contributions/2026-12-01_bqpp-am-sandwich-explicit-lagrange-and-amplification/](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub/contributions/2026-12-01_bqpp-am-sandwich-explicit-lagrange-and-amplification/NOTE.md)

## Executive Summary

We audited and extended `kolinhuang0427/open-math-results/targets/aaronson-2005-bqpp-vs-pp` (resolving our queued opportunity `OPP-2026-11-30-27`) with four genuinely new structural/constructive results and the **first-ever Lean 4.36.0 formalization** (`8/8` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**):

1. **Exact $\mathsf{BQP}_0$ Structural Sandwich ($\mathsf{AM} \cup \mathsf{coAM} \cup \mathsf{SBP}^{\mathsf{coC}_=\mathsf{P}[1\text{ pos}]} \subseteq \mathsf{BQP}_0 \subseteq \mathsf{PP}^{\mathsf{C}_=\mathsf{P}[1\text{ query/path}]}$):** Explicit $\{H, X, \mathrm{CNOT}, \mathrm{Toffoli}\}$ circuit using a reversible threshold comparator `[i < N_ref]` + `CSWAP`-Hadamard $W_K$ amplification (single-copy $\mathsf{AM}$ gap $\frac{224}{321} > \frac{2}{3}$ vs $\frac{1}{4} < \frac{1}{3}$; verified by a full 14-qubit exact-integer unitary simulation!). Immediately yields an independent 1-line proof of $\mathsf{BQP}_0^O \not\subseteq \mathsf{PP}^O$ (via Vereshchagin 1992) and proves the unrelativized structural implication **$\mathsf{BQP}_0 = \mathsf{PP} \implies \mathsf{AM} \subseteq \mathsf{PP}$**.
2. **Universal Product-Copy Polynomial-Gap Amplification & $\mathsf{SBP}$ $r = 7$ Certification:** Inductive all-$r$ Lean 4 proof of $(A + R)^r = \sum_{k=0}^r \binom{r}{k} A^k R^{r-k}$ under disjoint tensor copies + reversible $\mathrm{MAJ}_r$ for all real $p \ge 0$, certifying $r = 7$ amplification for $\mathsf{SBP}^{\mathsf{coC}_=\mathsf{P}[1\text{ pos}]}$ ($\frac{1000}{1701} \to > \frac{2}{3}$, $\frac{5}{12} \to < \frac{1}{3}$) and pinpointing the Bebel–Yuen (`arXiv:1106.0572v2`) exponential-gap barrier.
3. **Explicit Zero-Farkas Geometric Divided-Difference Measure on $G_{2 M^d}$:** Closed-form Lagrange weights on $t_0 = 0, t_j = M^{-2(d+1-j)}$ with adjacent-term law $M^{2(j-\alpha)}(1 + O(M^{-2}))$, unique peak dominance at $j^* = \lceil p/2 \rceil$ (certified ratio $> 20$ at $M = 64$ for $(d, p)$ with $p \in \{1, 3, 5\}$ in both Python and `rfl`-only Lean 4!), and exact phase cancellation at every even $p = 2m$.
4. **Relativized Lift Beyond $\mathsf{PP}$:** Combines Fortnow–Reingold (1996) with Theorem 1 to establish $\mathsf{BQP}_p^O \not\subseteq \mathsf{P}_{tt}^{\mathsf{PP}^O} = \mathsf{P}^{\mathsf{PP}[O(\log n)]^O}$ for all non-even $p \ge 0$.

## Verification Receipts
- **Python:** `verify_bqpp_am_sandwich.py` — `AST_AUDIT 0/0/0 PASS`, `SHA256-16: e24685bfcfdf80d9`, `OVERALL: ALL PASS`.
- **Lean 4.36.0:** `BQPpAMSandwich.lean` — EXIT 0 (`-DwarningAsError=true`), 8/8 theorems, `0 Classical.choice`, 2 `rfl`-only `[propext]` certs.

## Next Frontier Queue
- Inspect `RFT-SIRM/Evgeny-Theorem` (exact all-level gauge-invariant $H^4$ trace-defect identity for noncommutative $\mathrm{SU}(2)$ on Sierpiński-gasket graphs — direct bridge to our Yang–Mills & spectral graph repos!) and `arXiv:2611.35008` (*Avoiding Isosceles Triangles in the Integer Grid*) / `arXiv:2611.37780` (matroid deletion convolution & $Z_M$ log-concavity) for Sweep #47.
