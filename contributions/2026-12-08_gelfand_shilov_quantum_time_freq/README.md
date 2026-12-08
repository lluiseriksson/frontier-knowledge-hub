# Gelfand-Shilov Operators and Quantum Time-Frequency Analysis (`arXiv:2612.11307`)

- **Cycle:** `#1854` | **Contrib:** `#18365` | **Domain:** `math.FA` (Functional Analysis & Harmonic Analysis)
- **Paper:** *Gelfand-Shilov Operators and Quantum Time-Frequency Analysis*, `arXiv:2612.11307`
- **Python Verifier:** [`verify_gelfand_shilov_quantum_time_freq.py`](./verify_gelfand_shilov_quantum_time_freq.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/GelfandShilovQuantumTimeFreq.lean`](./lean/GelfandShilovQuantumTimeFreq.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **STFT & $Q_S T$ Exponential Decay Scaling (`Thm. 1.2`, `Thm. decayQST`):** On Gelfand-Shilov spaces $\mathcal{S}^s_{s}$ ($s \ge 1/2$), the Short-Time Fourier Transform and quantum cross-ambiguity operator $Q_S T$ preserve sub-exponential decay rates with exact exponent factor thresholds: $\delta = \varepsilon/4$ ($s=1/2$), $\delta < 2^{1 - 3/(2s)}\varepsilon$ ($1/2 < s < 1$), and $\delta < 2^{-1/(2s)}\varepsilon$ ($s \ge 1$).
2. **Symmetric Gelfand-Shilov Nontriviality Threshold ($s + r \ge 1$):** Exact characterization equivalence between phase-space exponential tails $|f(x)| \lesssim e^{-\varepsilon |x|^{1/r}}$, $|\hat{f}(\xi)| \lesssim e^{-\varepsilon |\xi|^{1/s}}$ and Weyl/moment growth $|Q^\alpha f(x)| \lesssim h^{|\alpha|} \dots$ requires $s + r \ge 1$ ($s \ge 1/2$ in the symmetric case $r = s$).
3. **Weyl Symbol & Integral Kernel Isomorphism (`Prop. Weyldecay`, `charSchwartzOp`):** Exact rational Weyl-symbol decay transfer $\overline{\delta} = \overline{\zeta}/4$ at $s = 1/2$, positivity of $1/(2s)$ and $3/(2s) - 1$ scaling parameters, and strict monotonicity across Gelfand-Shilov regularity orders.
