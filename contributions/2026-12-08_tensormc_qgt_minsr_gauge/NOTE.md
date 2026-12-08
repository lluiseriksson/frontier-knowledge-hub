# Notes on arXiv:2612.08627 — TensorMC Natural Gradients, minSR Push-Through Equivalence & Gauge-Free QGT Projection

- **arXiv ID:** `2612.08627`
- **Title:** *TensorMC: a Python library for tensor network calculations with Monte Carlo methods*
- **Domain:** Tensor Network Variational Monte Carlo / Quantum Geometric Tensor (`quant-ph`, `cond-mat.str-el`)

## Core Mathematical Structure Verified

1. **Full-SR vs minSR Exact Push-Through Equivalence (`eq:grad`, `eq:sr`, `eq:metric`):**
   With centered log-derivatives $\tilde{O}_{s,\alpha} = O_\alpha(s) - \bar{O}_\alpha$ ($s = 1,\dots,N_s$) and centered local energies $\tilde{e}_s = (H_{\mathrm{loc}}(s) - \bar{H})/N_s$, the empirical energy gradient and QGT are $g = \tilde{O}^T \tilde{e}$ and $S = \frac{1}{N_s}\tilde{O}^T \tilde{O}$. Under diagonal shift regularization $\varepsilon > 0$, solving the $N_p \times N_p$ full-SR system $(S + \varepsilon I_{N_p}) X = g$ agrees **identically** with solving the compressed $N_s \times N_s$ sample-space minSR system:
   $$X = \frac{1}{N_s}\tilde{O}^T \left(\frac{1}{N_s}\tilde{O}\tilde{O}^T + \varepsilon I_{N_s}\right)^{-1} \tilde{e},$$
   by the matrix push-through identity $A^T (A A^T + \varepsilon I)^{-1} = (A^T A + \varepsilon I)^{-1} A^T$.

2. **Exact Null-Space Gauge Projection & Energy Variance (`eq:precond`):**
   Gauge redundancy on PEPS virtual bonds induces an exact null space $\ker(S)$ spanned by invariant tangent vectors $v_{\text{gauge}}$ with $\tilde{O} v_{\text{gauge}} = 0$. Building an orthogonal projector / basis $Q$ spanning $\ker(\tilde{O})^\perp$ satisfies $S_{\text{red}} = Q^T S Q \succ 0$ and $(Q^T S Q) y = Q^T g, X = Q y$ with exact invariance $g^T v_{\text{gauge}} = 0$ and positive variational curvature $X^T S X \ge 0$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_tensormc_qgt_minsr.py` (`python -W error`, pure `fractions.Fraction` Gaussian elimination, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/TensormcQgtMinsrGauge.lean` (`20` constructive `Init`-only theorems in `namespace TensormcQgtMinsrGauge`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
