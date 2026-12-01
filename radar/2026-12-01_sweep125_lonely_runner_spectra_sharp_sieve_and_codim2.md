# Radar Sweep #125 — Arithmetic Structure of Lonely Runner Spectra (`arXiv:2611.38398`)

- **Date:** 2026-12-01
- **Source:** Tanupat Trakulthongchai, *"Arithmetic structure of Lonely Runner spectra"* (`arXiv:2611.38398`, `math.NT` / `math.CO`)
- **Opportunity ID:** `OPP-2026-12-01-147`
- **Contribution:** [`contributions/2026-12-01_lonely_runner_spectra_sharp_sieve_and_codim2/NOTE.md`](../contributions/2026-12-01_lonely_runner_spectra_sharp_sieve_and_codim2/NOTE.md)
- **Status:** **PROVED, VERIFIED & FORMALIZED** (exact zero-float Python `OVERALL: ALL PASS`, SHA-256 `5f9b0d46327fb54a7de2a886ab1b9558a32f033cb2f909b671a02f6477fa13a7`; Lean 4.36.0 `9/9` theorems, `2/9` literally 0-axiom, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `1.39s`)

## Key Unconditional Sharpenings & Resolutions

1. **$559{,}240\times$ Sharp $L^2$ Sieve Bound & Sublinear $L^3$ Bound (`Lemma 2.6`):** Retaining $\varphi(\Delta)/\Delta$ in `eq:inclexcl` gives the literally sharp universal bounds $F(\Delta)^2 \le 30\Delta$ (unique equality at $\Delta=30$) and $3F(\Delta)^3 \le 4900\Delta$ (equality at $\Delta=210$), cutting the effective threshold from $n > 4{,}194{,}304 C$ down to $n \ge \frac{15}{2} C$ and sublinear $n \ge 15\sqrt{C}$.
2. **Exact Hölder-Dual $\ell_1/\ell_\infty$ Refinement (`Lemma 2.3`):** Sharpens `Lemma 2.3` from $\alpha_2 / (2\|\vec{\lambda}\|_2)$ to $\alpha_\infty / (2\|\vec{\lambda}\|_1)$ (`1,258/1,265` strict improvements), unifying `Lemma 2.3` with Footnote 1 ($D(H_{\vec{\lambda}}) = \frac{1}{2\|\vec{\lambda}\|_1}$ for odd $\|\vec{\lambda}\|_1$).
3. **Explicit Codimension-2 Relative Spectra in $\mathcal{S}_2(\mathbb{T}^4)$ (Line 118 Open Task):** Computes $\mathcal{S}_2(H_{(1,1,1,0)})$ and $\mathcal{S}_2(H_{(2,1,0,0)})$ in $(1/6, 1/2)$: 100% of connected subtori in $\|\vec{c}_2\|_\infty \le 5$ land inside Kravitz's $\frac{1}{6} + \frac{1}{9s+3}$ (`Conjecture 1.1` confirmed on $(1/6, 1/2)$), with explicit infinite connected families realizing every $s \ge 1$ in both subtori plus the disconnectedness trap $\Delta((2,1,0,0),(1,-2,0,0)) = 5 \Rightarrow D = 3/10$.
4. **Zero-`Classical.choice` Lean 4.36.0 Formalization:** `LonelyRunnerSpectraSharp.lean` (`9/9` theorems, `2/9` 0-axiom, `0 Classical.choice`).
