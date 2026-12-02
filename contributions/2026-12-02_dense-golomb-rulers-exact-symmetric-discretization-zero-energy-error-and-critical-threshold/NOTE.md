# Exact Lemma 6.1 Deficit, Zero-Energy-Error Quadratic-Convergent Symmetric Discretization, and $2.52\times$ Critical-Threshold Compression for Dense Golomb Rulers (`arXiv:2612.00687`)

- **Original Paper & Author Attribution:** Patrizio Cintioli (Mathematics Division, School of Science and Technology, University of Camerino; `patrizio.cintioli@unicam.it`), *"On the Distribution of Dense Golomb Rulers"*, [`arXiv:2612.00687`](https://arxiv.org/abs/2612.00687) (December 2026).
- **Attribution Boundary:** Cintioli proved that the exact infimum of $2\sqrt{\alpha\beta}$ and $\alpha + \beta$ over the Carter–O'Bryant–Tao WT triples is $q_* = 4\sqrt{2}/3$ ($\alpha\beta \ge 8/9$), constructed matching deterministic and atomwise-symmetric strong witnesses via a renewal measure $\mu_0$ associated with $w_0(x) = 2(1-x)$ and a discrete symmetric mixture $K_m$ (Lemma 6.1, error $\varepsilon_m \le 2/m$), proved the explicit diameter lower bound Theorem 1.4 with critical-regime exclusion for $n \ge \max\{1600, 5\gamma\}$, and established Conjecture 4.1 uniformly over strong WT triples.
- **Our New Sharpenings & Machine Verification (Lluis Eriksson, `editor@airr.science`):**
  1. **Exact Closed Form & $2\times$ Sharpening of Lemma 6.1:** Evaluating Cintioli's discretization energy $B_m = \frac{1}{m^3}\sum_{j=1}^m \frac{j^4 - (j-1)^4}{j}$ in exact closed form proves, for every $m \ge 1$,
     $$\varepsilon_m = \frac{4}{3} - B_m = \frac{1}{m} - \frac{5}{3 m^2} + \frac{H_m}{m^3} < \frac{1}{m},$$
     strictly sharpening Lemma 6.1's bound $\varepsilon_m \le 2/m$ by a factor of $2$ (proved for all $m \ge 1$ in Lean 4!).
  2. **Zero-Energy-Error Moment-Matched Symmetric Discretization ($\Theta(1/m) \to \Theta(1/m^2)$):** Retaining Cintioli's exact rational weights $\pi_j = \frac{j^4 - (j-1)^4}{m^4}$ while replacing the right-endpoint nodes $a_j = j/m$ with the exact rational moment-matched nodes
     $$a_j^* = \frac{3\bigl(j^4 - (j-1)^4\bigr)}{4 m \bigl(j^3 - (j-1)^3\bigr)} \in \left(\frac{j-1}{m},\, \frac{j}{m}\right)$$
     yields **$B_m^* = K_m^*(0) = \frac{4}{3}$ EXACTLY ($\varepsilon_m^* = 0$)** for every $m \ge 1$ (proved for all $m \ge 1$ in Lean 4!) and cuts the uniform kernel error $\|K_m^* - K_0\|_\infty$ from $\Theta(1/m)$ to $\Theta(1/m^2)$: **`14.9x` at $m = 8$, `30.7x` at $m = 16$, `62.6x` at $m = 32$, and `126.5x` at $m = 64$**.
  3. **$2.00\times$–$2.52\times$ Compression of Theorem 1.4's Critical-Exclusion Threshold:** Pure-$\mathbb{Q}$ radical certification (and zero-axiom Lean 4 `decide`) proves that Theorem 1.4's explicit margin $\frac{4n}{9\gamma} - 1$ already holds for all **$n \ge 802$** (`2.00x` below $1600$), and strict critical-regime exclusion ($D > \frac{n^2 - q_* n^{3/2}}{\gamma}$ at $\gamma = 1$) already holds for all **$n \ge 636$** (`2.52x` below $1600$).

## Verification & Artifacts
- Pure-$\mathbb{Q}$ Python verifier: `verify_dense_golomb_rulers_sharp.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `OVERALL: ALL PASS`).
- Lean 4.36.0 formalization: `DenseGolombRulersSharp.lean` (`lean -DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `1` ZERO-AXIOM `decide` theorem).
- License: Code/Lean MIT; Notes CC-BY-4.0.
