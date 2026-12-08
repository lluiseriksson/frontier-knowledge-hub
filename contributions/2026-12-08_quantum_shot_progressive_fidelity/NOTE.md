# Notes on arXiv:2612.08644 — Optimizing Quantum Measurement Shots via Progressive Fidelity & Hellinger Convergence

- **arXiv ID:** `2612.08644`
- **Title:** *Optimizing Quantum Measurement Shots*
- **Domain:** Quantum Computing / Measurement Shot Optimization (`quant-ph`)

## Core Mathematical Structure Verified

1. **Minimal Shot Optimization & Quality Threshold Monotonicity (`sec:problem_def`):**
   For circuit $C$, noise configuration $\mathcal{N}$, quality tolerance $\alpha \in (0, 1)$, and Hellinger fidelity curve $F(s) \le F_{\mathrm{conv}}$, the optimal shot count is:
   $$s^*(\alpha) = \min \{s \in \mathcal{S} : F(s) \ge \alpha \cdot F_{\mathrm{conv}}\}.$$
   As $\alpha$ increases toward $1$, the feasible shot set shrinks monotonically, ensuring $s^*(\alpha_1) \le s^*(\alpha_2)$ for $\alpha_1 \le \alpha_2$.

2. **Empirical Hellinger Fidelity Bounds & Progressive Fidelity (`eq:PF`):**
   Given consecutive shot empirical distributions $\hat{p}_k^{(r)}, \hat{p}_{k+1}^{(r)}$ across $R$ repetitions, Progressive Fidelity averages empirical Hellinger overlaps:
   $$\mathrm{PF}(s_k) = \frac{1}{R}\sum_{r=1}^R F_H\!\left(\hat{p}_k^{(r)}, \hat{p}_{k+1}^{(r)}\right), \qquad F_H(p, q) = \left(\sum_x \sqrt{p_x q_x}\right)^2 \in [0, 1].$$
   Using exact Pythagorean / rational-square probability vectors $p_x = a_x^2 / S$ and $q_x = b_x^2 / S$, Cauchy–Schwarz verifies $0 \le F_H(p, q) \le 1$ identically over $\mathbb{Q}$, with $F_H(p, q) = 1 \iff p = q$, and strictly bounded classical TVD coupling $1 - \sqrt{F_H(p, q)} \le \frac{1}{2}\|p - q\|_1 \le \sqrt{1 - F_H(p, q)}$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_quantum_shot_progressive_fidelity.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/QuantumShotProgressiveFidelity.lean` (`20` constructive `Init`-only theorems in `namespace QuantumShotProgressiveFidelity`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
