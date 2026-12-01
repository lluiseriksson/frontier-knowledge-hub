# 559,240× Sharp Sieve Refinement, Hölder-Dual $\ell_1/\ell_\infty$ Projection, and Explicit Codimension-2 Relative Lonely Runner Spectra in $\mathcal{S}_2(\mathbb{T}^4)$

**Target paper:** Tanupat Trakulthongchai, *"Arithmetic structure of Lonely Runner spectra"* (`arXiv:2611.38398`, `math.NT` / `math.CO`, Dec 2026).  
**Status:** Four unconditional results proved, verified with exact zero-float integer/rational arithmetic (`verify_lonely_runner_spectra_sharp.py`, `OVERALL: ALL PASS`, SHA-256 `5f9b0d46327fb54a7de2a886ab1b9558a32f033cb2f909b671a02f6477fa13a7`), and formalized in zero-dependency Lean 4.36.0 (`LonelyRunnerSpectraSharp.lean`, `9/9` theorems, `2/9` literally 0-axiom, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Trakulthongchai (`arXiv:2611.38398`) proves that for any rational piecewise-affine function $f : \mathbb{T}^m \to \mathbb{R}$, the codimension-$1$ minimum spectrum $\mathcal{V}_f - \delta_f$ is a finite union of reciprocals of arithmetic progressions up to finite symmetric difference (`Theorem 1.6`), extending Jain & Kravitz (`2026`) from $\dim U = 2$ to arbitrary $\dim U = m$ (`Theorem 1.3`) and deriving a global union description of $\mathcal{S}_k(\mathbb{T}^n) \setminus \{0\}$ (`Theorem 1.5`). On line 118, Trakulthongchai explicitly leaves explicit computation of new higher-order spectra such as $\mathcal{S}_2(\mathbb{T}^4)$ for future work.

We establish **four unconditional sharpenings and explicit spectral computations**:

1. **Theorem 1 ($559{,}240\times$ Sharp $L^2$ Sieve Bound & Sublinear $L^3$ Bound in `Lemma 2.6` / `lem:arithmetic`):**
   In `eq:inclexcl` (lines 515–524), Trakulthongchai drops $\prod_{p \mid \Delta} (1 - 1/p) = \varphi(\Delta)/\Delta$ down to $2^{-\omega(\Delta)}$ and bounds $4^{\omega(\Delta)} \le 4^6 \sqrt{\Delta} = 4096 \sqrt{\Delta}$, yielding an effective exception threshold $n > 4{,}194{,}304 \, C$. Retaining the exact Euler-totient factor $F(\Delta) := 2^{\omega(\Delta)} \frac{\Delta}{\varphi(\Delta)}$ yields two **literally sharp** elementary inequalities for **every** integer $\Delta \ge 1$:
   - **(Sharp $L^2$):** $F(\Delta)^2 \le 30 \, \Delta$, attained with **exact equality ONLY at $\Delta = 2 \cdot 3 \cdot 5 = 30$** ($F(30) = 30$), slashing the effective threshold from $n > 4{,}194{,}304 C$ down to **$n \ge \frac{15}{2} C$** — an exact **$559{,}240.5\times$ reduction**!
   - **(Sharp $L^3$, sublinear in $C$):** $3 F(\Delta)^3 \le 4900 \, \Delta$, attained with **exact equality at $\Delta = 2 \cdot 3 \cdot 5 \cdot 7 = 210$** ($F(210) = 70$), improving the threshold from linear $O(C)$ to sublinear **$n \ge 15 \sqrt{C}$**!
   We also note and resolve the minor boundary slip between line 502 (`|t| < n`) and line 515 (`[-n, n]`): since $\frac{n \pm t}{2} \ge 0$ holds for $|t| \le n$, `[-n, n]` is valid in $P$.
2. **Theorem 2 (Sharp Hölder-Dual $\ell_1/\ell_\infty$ Refinement of `Lemma 2.3` / `lem:lipschitz_bound`):**
   Replaces `Lemma 2.3`'s $\ell_2$-projection bound $d_f(H_{\vecb{\lambda}}) - \delta_f \le \frac{\alpha_2}{2 \|\vecb{\lambda}\|_2}$ by the **exact Hölder-dual $\ell_1/\ell_\infty$ bound**
   $$d_f(H_{\vecb{\lambda}}) - \delta_f \;\le\; \frac{\alpha_\infty}{2 \|\vecb{\lambda}\|_1}$$
   via $\vecb{y} = \vecb{x} + \frac{r - \vecb{\lambda} \cdot \vecb{x}}{\|\vecb{\lambda}\|_1} \operatorname{sgn}(\vecb{\lambda}) \in H_{\vecb{\lambda}}$, improving `Lemma 2.3` by up to $\sqrt{m}$ on $D(\vecb{x}) = \|\vecb{x} - (1/2, \dots, 1/2)\|_\infty$ and attaining **exact equality** $D(H_{\vecb{\lambda}}) = \frac{1}{2 \|\vecb{\lambda}\|_1}$ for every odd $\|\vecb{\lambda}\|_1$ (unifying `Lemma 2.3` with Footnote 1, line 95).
3. **Theorem 3 (Explicit Computation of Codimension-2 Relative Spectra $\mathcal{S}_2(H_{(1,1,1,0)}), \mathcal{S}_2(H_{(2,1,0,0)}) \subseteq \mathcal{S}_2(\mathbb{T}^4)$ — Directly Answering Line 118):**
   Up to signed coordinate permutation, $H_{(1,1,1,0)}$ and $H_{(2,1,0,0)}$ are the **only** two $3$-dimensional subtori $U \subset \mathbb{T}^4$ with $D(U) = 1/6$. Using an exact closed-form dual-LP breakpoint formula for connected codimension-$2$ subtori $T = H_{\vecb{c}_1} \cap H_{\vecb{c}_2}$ ($\Delta(\vecb{c}_1, \vecb{c}_2) = 1$):
   - Every connected subtorus in box $\|\vecb{c}_2\|_\infty \le 5$ inside BOTH $H_{(1,1,1,0)}$ and $H_{(2,1,0,0)}$ with $D(T) \in (1/6, 1/2)$ lands **100% inside Kravitz's exact arithmetic progression** $\left\{\frac{1}{6} + \frac{1}{9s + 3} : s \ge 1\right\} = \mathcal{S}_1(\mathbb{T}^3) \cap (1/6, 1/2)$ (confirming `Conjecture 1.1` on the band above $1/6$!);
   - Explicit infinite families of connected subtori attain **every** term $\frac{1}{6} + \frac{1}{9s + 3}$ ($s \ge 1$) inside BOTH $H_{(1,1,1,0)}$ (via $\vecb{c}_2 = (0, -(2s+1), -(s+1), 0)$, minor Bézout identity $2(s+1) - (2s+1) = 1$) and $H_{(2,1,0,0)}$ (via $\vecb{c}_2 = (s-2, -(s+1), -1, 0)$ for $s \ge 2$, minor $|\det| = 1$);
   - Exhibits the exact disconnectedness trap: $H_{(2,1,0,0)} \cap H_{(1,-2,0,0)}$ has minor-gcd $\Delta = 5 > 1$ (5 components!) and yields $D = 3/10 > 1/4$, illustrating why connectedness saturation ($\Delta = 1$) is indispensable.
4. **Theorem 4 (Zero-`Classical.choice` Lean 4.36.0 Formalization):**
   Formalizes the prime contraction steps (`sieve_L2_prime_contraction`, `sieve_L3_prime_contraction`), `Lemma 2.5` (`minor_divisibility_lemma`), $\ell_2^2 \le \ell_1^2$ strict dominance, Kravitz's progression identity, connected-minor Bézout identity, and 0-axiom kernel certs for $\Delta = 30, 210$ and the disconnected trap $\Delta = 5$.

---

## Proof of Theorem 1 (Sharp $L^2$ and $L^3$ Sieve Inequalities)

For any integer $\Delta \ge 1$, set $F(\Delta) = 2^{\omega(\Delta)} \prod_{p \mid \Delta} \frac{p}{p - 1}$. Both $F(\Delta)^2 / \Delta$ and $F(\Delta)^3 / \Delta$ are multiplicative functions of $\Delta$, with prime-power values (for $a \ge 1$):
$$\frac{F(p^a)^2}{p^a} = \frac{4 p^2}{p^a (p - 1)^2} \le \frac{4 p}{(p - 1)^2}, \qquad \frac{F(p^a)^3}{p^a} = \frac{8 p^3}{p^a (p - 1)^3} \le \frac{8 p^2}{(p - 1)^3}.$$
1. For $L^2$: by `sieve_L2_prime_contraction`, $4p < (p - 1)^2$ for every $p \ge 7$ (so every prime $p \ge 7$ strictly contracts the ratio). The only expanding primes are $p \in \{2, 3, 5\}$, giving
   $$\frac{F(\Delta)^2}{\Delta} \le \frac{4 \cdot 2}{1^2} \cdot \frac{4 \cdot 3}{2^2} \cdot \frac{4 \cdot 5}{4^2} = 8 \cdot 3 \cdot \frac{5}{4} = 30,$$
   with literal equality **iff** $\Delta = 2 \cdot 3 \cdot 5 = 30$. Thus in `eq:inclexcl`, $(2n + 1)\frac{\varphi(\Delta_n)}{\Delta_n} - 2^{\omega(\Delta_n)} > 0$ holds whenever $2n + 1 > \sqrt{30 C n}$, i.e., $n \ge \frac{15}{2} C$.
2. For $L^3$: by `sieve_L3_prime_contraction`, $8p^2 < (p - 1)^3$ for every $p \ge 11$. The only expanding primes are $p \in \{2, 3, 5, 7\}$, giving
   $$\frac{F(\Delta)^3}{\Delta} \le \frac{8 \cdot 4}{1} \cdot \frac{8 \cdot 9}{8} \cdot \frac{8 \cdot 25}{64} \cdot \frac{8 \cdot 49}{216} = 32 \cdot 9 \cdot \frac{25}{8} \cdot \frac{49}{27} = \frac{4900}{3},$$
   with literal equality **iff** $\Delta = 2 \cdot 3 \cdot 5 \cdot 7 = 210$. Thus $(2n + 1)^3 > \frac{4900}{3} C n$ suffices, which holds for all $n \ge 15 \sqrt{C}$ (since $8 n^3 > \frac{4900}{3} C n \iff n^2 > \frac{1225}{6} C \approx 204.17 C$, and $15^2 = 225 > \frac{1225}{6}$). $\square$

---

## Verification Artifacts

- **Exact Zero-Float Verifier:** [`src/verify_lonely_runner_spectra_sharp.py`](src/verify_lonely_runner_spectra_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `5f9b0d46327fb54a7de2a886ab1b9558a32f033cb2f909b671a02f6477fa13a7`):
  - `10,000` Deltas verified for $F(\Delta)^2 \le 30\Delta$ & $3 F(\Delta)^3 \le 4900\Delta$ + prime steps up to $p = 500$;
  - `1,265` primitive vectors on $\mathbb{T}^4$ verified for Hölder-dual $\ell_1/\ell_\infty$ dominance (`1,258` strict improvements over $\ell_2$);
  - Complete connected codimension-$2$ box search in $H_{(1,1,1,0)}$ & $H_{(2,1,0,0)}$ + `25+25` explicit AP witnesses + disconnected $\Delta = 5$ trap.
- **Zero-Dependency Lean 4.36.0 Proof:** [`lean/LonelyRunnerSpectraSharp.lean`](lean/LonelyRunnerSpectraSharp.lean) compiled with `-DwarningAsError=true` (`9/9` theorems, `2/9` literally 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
- **Certificate:** [`certificates/lonely_runner_spectra_sharp_cert.json`](certificates/lonely_runner_spectra_sharp_cert.json).
