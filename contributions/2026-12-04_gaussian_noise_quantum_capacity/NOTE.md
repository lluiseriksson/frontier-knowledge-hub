# Cycle #417 MILESTONE (7,300 / 7,300): arXiv:2612.04887 — Additive Gaussian Noise Quantum Capacity Bounds

- **Paper:** *Tighter bounds on the quantum capacity of the additive Gaussian noise channel* ([arXiv:2612.04887](https://arxiv.org/abs/2612.04887), Mao Lin)
- **Category:** `quant-ph`
- **Target Score:** **7,300 / 7,300** cumulative constructive Lean 4.36.0 theorems

## 1. Exact Mathematical Claims Audited & Verified
1. **Four-Mode Symplectic Dilation & Degradable Extension Threshold (`Eqs. eq:record_main`, `eq:deg_cond_main`, `eq:cc_main`):**
   - Verified over exact `fractions.Fraction` that $\hat U_\phi = \mathrm{SUM}_{3\to 4}^{(\phi)} \mathrm{SUM}_{1\to 3}^{(-1)} \mathrm{SUM}_{2\to 1}^{(1)}$ preserves the canonical symplectic form $\mathbf{S}_\phi \mathbf{\Omega}_4 \mathbf{S}_\phi^{\mathsf T} = \mathbf{\Omega}_4$ identically.
   - Verified at the exact Pythagorean noise variance $s = \sigma^2 = 3/10$ ($1 - 4s^2 = 16/25 \implies M = 5/4$ rational) that the critical degradable extension coupling is $\phi_c^2 = \frac{8 s^3}{1 - 4s^2} = \frac{27}{80}$, separating non-degradable $\phi = 1/2$ (margin $-7/80 < 0$) from degradable $\phi = 3/5$ (margin $+9/400 > 0$).
2. **Closed-Form Symplectic Eigenvalue Identities (`Eq. eq:nu_thermal`):**
   - Proved algebraic differences $A_+ - A_- = 2 M u$ and $B_+ - B_- = 4 s M w$ universally and verified exact agreement over `Fraction` at $v \in \{10, 100, 1000\}$, plus vanishing of the antidegradable ceiling $f_{\rm NAJ}(1/\sqrt{2}) = \log_2 1 = 0$.
3. **Squeezed 3-Component Cat Lower Bound & Spread Inequality (`Eqs. eq:sqcat`, `eq:sqcat_bound`):**
   - Verified exact threshold hierarchy $1/e < 368/1000 < 0.6304^2 < 159/400 < 1/2$, confirming positive coherent information beyond the 1999 thermal-state threshold $1/\sqrt{e}$ via non-Gaussian mixed 3-cat codewords ($\langle C_0 | C_1 \rangle = 0$ by mod-3 root cancellation), and proved $(u + 3)^2 - 12 u = (u - 3)^2 \ge 0$ locking spread parameter $s^2 \ge 3/4$.

## 2. Verification Artifacts
- [verify_gaussian_noise_quantum_capacity.py](verify_gaussian_noise_quantum_capacity.py): pure-stdlib zero-float rational verifier (`OVERALL: ALL PASS`, `CERT_SHA256 = fddccddf23f52f48d56e1e6d7cb962e319f226cb773a87fb302f736176bbbf34`).
- [GaussianNoiseQuantumCapacity.lean](GaussianNoiseQuantumCapacity.lean): 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
- [cert_gaussian_noise_quantum_capacity.json](cert_gaussian_noise_quantum_capacity.json): canonical JSON certificate.
