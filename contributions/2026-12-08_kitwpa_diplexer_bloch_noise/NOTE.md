# Integrated Three-Wave-Mixing KI-TWPA: Symplectic Bloch Dispersion, Ratio-Canceled Noise & TLS Power Saturation (Cycle #1480)

- **Source paper:** `arXiv:2612.07832` (*Three-Wave-Mixing Kinetic-Inductance Traveling-Wave Parametric Amplifier with Integrated Diplexers and Bias Tees*, Linus Hektor, Thomas Descamps, Vittorio Buccheri, Robert Rehammar, Andrea Giachero, Simone Gasparinetti)
- **Verification suite:** [verify_kitwpa_diplexer_noise.py](verify_kitwpa_diplexer_noise.py) (exact `fractions.Fraction` / $\mathbb{Q}[i]$, zero float, SHA-256 certificate)
- **Lean 4.36.0 formalization:** [KitwpaDiplexerNoise.lean](lean/KitwpaDiplexerNoise.lean) (20 constructive `Init`-only theorems, 0 sorry, 0 classical/quotient axioms)

## Mathematical Summary

1. **Symplectic Unit-Cell / Supercell $ABCD$ Matrices & Finger-Inductance Bragg Thresholds:**
   Over $\mathbb{Q}[i]$, series inductance matrices $S(L) = \begin{pmatrix} 1 & i\omega L \\ 0 & 1 \end{pmatrix}$ and shunt finger admittance matrices $P(Y) = \begin{pmatrix} 1 & 0 \\ Y & 1 \end{pmatrix}$ satisfy $\det = 1$. Hence any periodic supercell $T_{\mathrm{sc}} = T_{\mathrm{u}}^{N_{\mathrm{u}}/2} T_{\mathrm{l}}^{N_{\mathrm{l}}} T_{\mathrm{u}}^{N_{\mathrm{u}}/2}$ satisfies:
   - Exact unimodularity $\det T_{\mathrm{sc}} = 1$;
   - Palindromic similarity trace invariance $\operatorname{Tr}(T_{\mathrm{u}}^{a} T_{\mathrm{l}}^{b} T_{\mathrm{u}}^{a}) = \operatorname{Tr}(T_{\mathrm{u}}^{2a} T_{\mathrm{l}}^{b})$;
   - Exact rational passband characterization $|\operatorname{Tr}(T_{\mathrm{cell}})/2| \le 1$ with $Y = \frac{2i\omega C}{2 - \omega^2 L_f C}$:
     $$\operatorname{Tr}(T_{\mathrm{cell}}) = 2 - \frac{2\omega^2 L C}{2 - \omega^2 L_f C} \in [-2, 2] \iff 0 \le \omega^2 \le \frac{4}{(L + 2L_f)C} < \frac{2}{L_f C}.$$
   - Linear delay cancellation: $K^\ast(\omega_p) - 2K^\ast(\omega_p/2) = K(\omega_p) - 2K(\omega_p/2)$ for $K^\ast(\omega) = K(\omega) - \omega T_0$.

2. **Receiver-Scale-Invariant Added Noise & Transmon Calibration:**
   In $N_{\mathrm{sys}} = \frac{P_{\mathrm{in}}}{\hbar\omega_q B_{\mathrm{eff}}} \frac{P_{\mathrm{noise}}}{P_{\mathrm{tone}}}$ (Eq. `eq:nsys`), any nonzero receiver gain scale $\kappa$ cancels identically, while excess loss splitting $s \in [0, 1]$ maps $A' = A - s L_q$ with $N_{\mathrm{add}} = N_{\mathrm{sys}}^{\mathrm{TWPA}} - N_{\mathrm{in}} - \frac{N_{\mathrm{sys}}^{\mathrm{thr}} - N_{\mathrm{in}}}{G}$. At the measured parameters ($N_{\mathrm{sys}}^{\mathrm{TWPA}} = 2.2$, $N_{\mathrm{sys}}^{\mathrm{thr}} = 13.0$, $N_{\mathrm{in}} = 0.503$, $G_{\mathrm{lin}} = 30.2$), exact rational evaluation yields $N_{\mathrm{add}} \approx 1.2837$ photons, consistent with $1.3 \pm 0.1$.

3. **Quartic Kinetic Inductance & Pump-Shifted TLS Critical Power:**
   The dc kinetic inductance law $L(I_{\mathrm{dc}}) = L(0)[1 + (I_{\mathrm{dc}}/I_2^\ast)^2 + (I_{\mathrm{dc}}/I_4^\ast)^4]$ strictly exceeds the quadratic truncation by $(I_{\mathrm{dc}}/I_4^\ast)^4 > 0$, while the pump-shifted TLS critical power $P_c^{\mathrm{on}}(P) = P_c\big(1 + \frac{\eta}{1 + P/P_x}\big)$ is strictly bounded inside $(P_c, P_c(1+\eta)]$ and strictly decreases as $P$ grows.
