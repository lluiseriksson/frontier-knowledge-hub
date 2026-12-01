# Radar Sweep #180 — Beating Metric Distortion 3 by Randomizing over Two Candidates (`arXiv:2611.39974`)

- **Date:** 2026-12-01
- **Paper:** Masoud Seddighin & Saeed Seddighin, *"Beating Metric Distortion 3 by Randomizing over Two Candidates"* (`arXiv:2611.39974`, `cs.GT`)
- **Contribution:** #173 (`contributions/2026-12-01_metric_distortion_two_cand_sharp/`)
- **Opportunity ID:** `OPP-2026-12-01-204`
- **Status:** **RESOLVED & FORMALIZED** (`6/6` zero-float exact-$\mathbb{Z}/\mathbb{Q}$ PASS, `8/8` Lean 4.36.0 theorems, `2/8` 0-axiom, `0 Classical.choice`)

## Key Findings & Sharpenings
1. **`210.5×` Iterated-Exponential Tower Collapse (`4,000 -> 19` Levels, Exponent `-16 -> -5`):**
   - Tightened block mass interval $[1/20, 3/4] \to [833/10000, 51/100]$, coupled-veto tilt $\theta = \frac{1}{100}\min(s,1-s)$ boosting protected mass `3.88×` ($\kappa = s^2/4 \to \frac{97}{100}s^2$), and integrated the quadratic recurrence $s_{j+1} \le s_j - \frac{12}{25} s_j^2$ instead of linearizing at $1/20$, certifying contradiction at **step `19`** ($s_{19} = 83247/10^6 < 833/10000$) — eliminating **3,981** iterated exponentials and cutting per-level exponent `-16 -> -5`!
2. **Partial Resolution of Open Problem 1 (Cai–Gao–Ramakrishnan–Wang EC'26 Uniform 50/50 Conjecture) for ALL $r > 1/3$:**
   - Using $\alpha$-mixed weighted veto $\mu_2(\alpha) = \alpha\,\mathrm{Unif}(U) + (1-\alpha)\,\mathrm{Unif}(V\setminus U)$ with $\alpha^* = \max(0, 3r - 1 - r^2)$, the **exact uniform 50/50 lottery** achieves distortion $\le 1/r < 3$ on $(1/3, \frac{3-\sqrt{5}}{2}]$ and $\le 3 - r < 2.6181$ on $[\frac{3-\sqrt{5}}{2}, 1)$ (e.g. `5/2` at $r=1/2$ vs naive `3.0`; `9/4` at $r=3/4$ vs naive `5.0`)!

## Verification
- Verifier: `contributions/2026-12-01_metric_distortion_two_cand_sharp/src/verify_metric_distortion_two_cand_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `8a67afa8ca0699c277817331900c4434a4bc86d2cb500e2e25bcc74e73dcdb68`)
- Lean 4.36.0: `contributions/2026-12-01_metric_distortion_two_cand_sharp/lean/MetricDistortionTwoCandSharp.lean` (`8/8` thms, `2/8` 0-axiom, `0 Classical.choice`, `1.66s`)
