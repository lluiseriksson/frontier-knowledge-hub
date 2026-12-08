# Contribution #1472: Spectral Recovery Learning for Measurement-Free Quantum Error Correction

- **Original Paper:** Chia-Tso Lai, Andreas Sturm, Jan Schnabel, *Spectral Recovery Learning for Measurement-Free Quantum Error Correction*, [arXiv:2612.07634](https://arxiv.org/abs/2612.07634) (`quant-ph`)
- **Verified Scope:**
  1. **Pauli Transfer Matrix (PTM) Mode Mixing & Three-Qubit Majority-Vote Identity:** Under bit-flip noise with PTM $K = \mathrm{diag}(1, 1, 1-2p, 1-2p)$, standard majority-vote QEC reconstructs $\langle Z_L \rangle_{\mathrm{out}} = \frac{1}{2}(\langle Z_1 \rangle + \langle Z_2 \rangle + \langle Z_3 \rangle - \langle Z_L \rangle)_{\mathrm{noisy}} = (1 - 6p^2 + 4p^3)\langle Z_L \rangle_{\mathrm{in}}$, improving logical attenuation $(1-2p)^3 \to 1-2p_L$ with $p_L = 3p^2 - 2p^3 < p$ for all $0 < p < \frac{1}{2}$.
  2. **Deterministic CSS Three-Setting Spectral Loss:** For any $[[n,1,d]]$ CSS code, global $Z$, $X$, and fixed per-qubit $Y_L = i X_L Z_L$ measurement bases measure all $n-1$ stabilizers and logical operators in exactly three settings independent of code distance $n$.
  3. **ABC-Decomposed Gate Budget & Break-Even Error Rate:** Under trace depolarizing noise $q = \frac{4^m}{4^m - 1}p$ ($4p_{1q}/3$ and $16p_{2q}/15$), encoding + decoding yields $N_{\mathrm{blk}} = Ln(n+1)$, $N_{2q} = 4Ln(n+1)$, $N_{1q} = 2[5Ln(n+1) + 2(n+1)(L+1)]$, effective decay $C_{\mathrm{count}} = 2[\frac{5}{2}Ln(n+1) + \frac{1}{5}(n+1)(L+1)]$, and exact break-even threshold $p_{2q}^{\mathrm{crit}} = \frac{1}{C}\ln\!\left(\frac{\langle F\rangle_{\mathrm{ideal}} - 1/2}{\langle F\rangle_{\mathrm{ref}} - 1/2}\right)$ bracketed by its cost- and log-linearized approximations.
- **Verification Artifacts:**
  - Pure stdlib exact-rational Python verifier (`verify_spectral_recovery_qec_ptm.py`, zero `float`).
  - Zero-import constructive Lean 4.36.0 formalization (`lean/SpectralRecoveryQecPtm.lean`, 20 theorems, `-DwarningAsError=true`, core axioms only).
