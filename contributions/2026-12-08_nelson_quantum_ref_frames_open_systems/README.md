# Quantum Reference Frames and Open-System Nelson Stochastic Mechanics

- **arXiv ID:** `2612.11379` (`quant-ph`)
- **Author:** J. K. Korbicz
- **Paper:** *New view on quantum reference frames and its connection to open systems*
- **Corpus Coordinates:** Batch 255 (`#1983`), `SW=19990`, `CN=18494`

## Summary of Verified Results

1. **Nelson Forward/Backward Velocity Decomposition & Reference-Frame Mass Transformation (`dxt`, `dx-t`):**
   Pure-`Fraction` verification confirms exact algebraic bijections between forward/backward Nelson drift fields $(b_+, b_-)$ and current/osmotic velocities $v = \frac{1}{2}(b_+ + b_-)$, $u = \frac{1}{2}(b_+ - b_-)$ (`b_+ = v + u`, `b_- = v - u`), additive center-of-mass / relative diffusion splitting $\frac{1}{M} + \frac{1}{m} = \frac{M + m}{M m}$ for the reduced relative frame $m_{\mathrm{red}}$, and Galilean boost invariance $v' - v = \text{const}$ leaving osmotic velocity $u$ invariant.
2. **Constructive Lean 4.36.0 (`Init`-only):**
   `lean/NelsonQuantumRefFramesOpenSystems.lean` proves 20 axiom-clean constructive theorems (`ALL_ZERO_BAD`, `-DwarningAsError=true`) for Nelson current/osmotic velocity identities, boost invariance of $u$, reduced-mass harmonic combinations, forward/backward symmetry, and time-reversal flips.

## Verification

- Python (`python -W error verify_nelson_quantum_ref_frames_open_systems.py`): zero-float exact rational stochastic-mechanics verification.
- Lean 4.36.0 (`lean/NelsonQuantumRefFramesOpenSystems.lean`): 20/20 verified theorems, zero `sorry`/`omega`/`simp`/`Classical.choice`.
