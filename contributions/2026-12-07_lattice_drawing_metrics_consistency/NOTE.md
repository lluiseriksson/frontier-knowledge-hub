# Cycle #1393 — Quality Metrics for Lattice Drawings and Their Consistency Across Scaled Views

- **Source:** [arXiv:2612.07283](https://arxiv.org/abs/2612.07283) (`cs.CG`)
- **Authors:** Marcel Nöhre, Anurag Sharma, Gerd Stumme
- **Scope:** Exact rational (`fractions.Fraction`) verification across formal concept / poset lattices ($B_2$, $M_3$, $N_5$, $B_3$) of the paper's lattice-drawing quality metrics (`metrics.tex`: tightened edge-crossing bound $\mathcal{X}_{\max} = \binom{|E|}{2} - \mathcal{X}_{\text{deg}} - \mathcal{X}_{\text{comp}}$, layer consistency $\mathrm{LC}$, symmetry $\mathrm{SY}$, slope economy $k_{\min} = \max_v \max(\deg^\uparrow(v), \deg^\downarrow(v))$, slope parallelism $\mathrm{SP}$ over transposed pairs $T(L)$, quadratic clearance score $\varphi_{\tau,f}(d)$) and cross-view order consistency Kendall $\tau_b^2 = \frac{(k-r)^2}{(n-t_1)(n-t_2)} \in [0, 1]$ with horizontal mirror-invariance and exact permutation null $p$-value (`consistency.tex`), plus 20 zero-axiom constructive Lean 4.36.0 theorems.

## Verified Artifacts
- Python verifier (`-W error`, exact `Fraction`): [`verify_lattice_drawing_metrics_consistency.py`](verify_lattice_drawing_metrics_consistency.py)
- Lean 4.36.0 module (20 theorems, `BAD_AXIOMS=0`): [`LatticeDrawingMetricsConsistency.lean`](lean/LatticeDrawingMetricsConsistency.lean)
