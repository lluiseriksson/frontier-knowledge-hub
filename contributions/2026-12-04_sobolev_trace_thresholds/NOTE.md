# Cycle #371: Optimal Sobolev Trace Inequalities on Manifolds with Boundary (`arXiv:2612.04999`)

- **arXiv ID:** `2612.04999` (`math.FA`, `math.AP`, `math.DG`)
- **Authors:** Qinfeng Jiang, Xuanlin Shu, Hua-Yang Wang
- **Contribution ID:** `contributions/2026-12-04_sobolev_trace_thresholds`
- **Target Theorem Milestone:** `6,380 / 6,380` cumulative machine-checked Lean 4.36.0 theorems

## Summary of Audited Claims & Exact Verifications

1. **Complete Sharp Exponent Curve $\Theta(n,p)$ & Transition Equivalences (`Thm. integrated:main`, `v6:parameter-conversion`, `v6:plane-conversion`):**
   - Evaluated the four-regime piecewise classification $\Theta(n,p)$ ($n \ge 3$) and three-regime planar classification $\Theta(2,p)$ using exact rational quadratic-surd comparison (`(2p-1)^2 < 4n - 3`, ZERO floats) across `153` grid points in $n=2\dots 12$.
   - Verified every equivalence (`q <= p/(p-1) <-> p <= 2 - 1/n`, `alpha >= p - 1 <-> p <= (1+sqrt(4n-3))/2`, `alpha >= 1 <-> p <= (n+1)/2`), the continuous gluing across all `54` boundary pairs (including $n=3$ where $(1+\sqrt{9})/2 = 2 = (n+1)/2$ collapses the third regime), and proved $n^2 - (4n-3) = (n-1)(n-3) > 0 \iff n \ge 4$, explaining why the endpoint $\theta = p$ at $p = (n+1)/2$ is excluded if and only if $n \ge 4$.

2. **Energy Deficit Coefficient & Truncated Bubble Optimality (`Props. integrated:uncut-negative`, `opt:prop:cutcounter`):**
   - Verified exact Case-1 ball deficit rational coefficient identity $\frac{1}{2}\!\left(p - 2 + \frac{n+\alpha-2}{\alpha-1}\right) = \frac{(p-1)(n-p)}{n+1-2p} > 0$ (`68` pairs).
   - Verified the truncated bubble `(u_\lambda - h_\lambda)_+` boundary $L^p$ exponent identity $\alpha + (p-1-\alpha)\frac{\alpha-1}{\alpha} = p - \frac{p-1}{\alpha}$ and sharp cutoff exponent $\frac{p\alpha}{p\alpha-(p-1)} = \frac{p(n-p)}{p(n-p)-(p-1)^2} \in (\tfrac{p}{p-1}, \tfrac{p}{\alpha}) \subset (1, p)$ (`17` regime-3 tuples).

## Artifacts & Checks
- Python verifier: [verify_sobolev_trace_thresholds.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_sobolev_trace_thresholds/verify_sobolev_trace_thresholds.py) (`python -W error`, pure stdlib exact rational & quadratic arithmetic, zero floats)
- JSON certificate: [cert_sobolev_trace_thresholds.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_sobolev_trace_thresholds/cert_sobolev_trace_thresholds.json)
- Lean 4.36.0 proof: [SobolevTraceThresholds.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_sobolev_trace_thresholds/SobolevTraceThresholds.lean) (`20` theorems, `lean -DwarningAsError=true`, zero `sorry`, zero warnings, zero `Classical.choice`)
