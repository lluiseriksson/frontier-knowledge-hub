# Audit & Verification Note — arXiv:2612.05323

**Title:** Planted Matchings in Random Hypergraphs  
**arXiv ID:** `arXiv:2612.05323` (`math.PR` / `math.CO` / `cs.IT` / `stat.TH`)  
**Repository Registration:** MSI `frontier-knowledge-hub-msi2` — Cycle #326  
**Overlap Check (`OV=0`):** Verified zero prior entries across `radar/`, `contributions/`, `dispatch/`, and `ledger/`.

---

## 1. Executive Audit Summary

**Overall Verdict:** **CLEAN PASS** — all analytical thresholds, degree-fluctuation detection variances/means, $\mathbb{F}_2$ incidence-matrix Gaussian elimination conditions, small-exchange isolation decay, and Table 1 numerical enclosures verify cleanly under pure-stdlib `Fraction` arithmetic and constructive Lean 4.36.0 proofs.

Key components audited and independently verified (`draft.tex` + `01_intro.tex`..`08_conclusion.tex`):
1. **Detection Variance & Mean Separation (`Section 7`, `T1`–`T3`):**
   - Verified exact algebraic separation $\mu_0 - \mu_1 = 1 - \frac{1}{n}$ for $s = m + n$, threshold $\tau_n = \frac{s(s-1)}{n^2} - \frac{1}{2}(1 - \frac{1}{n})$, pairwise-uncorrelated collision variance $\mathrm{Var}(A_r) = 4\binom{r}{2}\frac{1}{n}(1-\frac{1}{n})$, and isolation negative-covariance inequality $1 - 2x \le (1-x)^2$.
2. **Exact Recovery & Converse Threshold Enclosures (`Table 1`, `Sections 2–4`, `T7`–`T15`):**
   - Verified via zero-float rational Taylor brackets for $\exp$ and $\log$:
     - First-moment fixed point $d_{\mathrm{FM}}(3) \in (6.17654, 6.17656)$ (matches printed `6.17655`).
     - Noise-count conditioned bound $d_{\mathrm{cond}}(3) \in (6.57456, 6.57458)$ (matches printed `6.57457`).
     - Baseline change-of-measure converse $d_{\mathrm{DC}}(3) \in (6.89469, 6.89471)$ (matches printed `6.89470`).
     - Peeling threshold $d_{\mathrm{peel}}(3) \in (3.50889, 3.50891)$ (matches printed `3.50890`).
   - Verified `Table 1` pre-rounding gap monotonicity across $k = 3,4,5,6$ against $e^{k-1} - \frac{1}{2}$ (`0.072113 -> 0.011698 -> 0.002054 -> 0.000372`).
3. **Efficient Algorithms & Small-Model Counting (`Sections 2.1, 3.1, 6.2`, `T4`–`T6`, `T16`–`T20`):**
   - Exact finite enumeration check of planted-trick Radon–Nikodym identity $\mathbb{E}_{\mathbb{Q}_s}[Z] = B_n\binom{s}{n}/\binom{N}{n}$ on concrete $(k=3, n=2)$ bipartite/tripartite hypergraphs, plus $\mathbb{F}_2$ parity uniqueness ($\pi_1 = \dots = \pi_k$) for the incidence matrix linear system $Ax^* = \mathbf{1}$ when $d < (k-1)/4$.

---

## 2. Exact Computational & Formal Verification

1. **Zero-Float Exact Python Verifier (`src/verify_planted_hypergraph_matchings.py`):**
   - Pure stdlib `Fraction` & exact integer arithmetic (`0` floats, `0 float()`), checking finite hypergraph Radon–Nikodym identity, exact rational bracket enclosures for $d_{\mathrm{FM}}(3), d_{\mathrm{cond}}(3), d_{\mathrm{DC}}(3), d_{\mathrm{peel}}(3), e^{k-1}-1/2$, $\mathbb{F}_2$ Gaussian rank on synthetic $k$-partite planted matchings, and Section 7 variance/threshold identities, emitting SHA-256 JSON certificate.
2. **Lean 4.36.0 Formalization (`lean/PlantedHypergraphMatchings.lean`):**
   - Zero-dependency constructive 20-theorem proof (`T1`–`T20`) compiled with `lean -DwarningAsError=true` (`0 sorry`, `0 warnings`, `0 Classical.choice`).
