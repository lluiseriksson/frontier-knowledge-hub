# Systematic Polar Coding and Bombe Mod-$r$ Polarization (`arXiv:2612.11412`)

- **Cycle:** `#1864` | **Contrib:** `#18375` | **Domain:** `cs.IT` (Information Theory & Error-Correcting Codes)
- **Paper:** `arXiv:2612.11412` (Systematic Kronecker Polar Coding & Mod-$r$ Channel Polarization)
- **Python Verifier:** [`verify_polar_kernel_systematic_encoding.py`](./verify_polar_kernel_systematic_encoding.py) (`python -W error`, exact integer/modular arithmetic)
- **Lean 4.36.0 Module:** [`lean/PolarKernelSystematicEncoding.lean`](./lean/PolarKernelSystematicEncoding.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Arikan Lower-Triangular Kernel Involutiveness (`Eq. polar F mat`, `polar G mat`):** For $F = \begin{bmatrix} 1 & 0 \\ 1 & 1 \end{bmatrix}$ and $G_N = F^{\otimes n}$ ($N = 2^n$), $F^2 \equiv I_2 \pmod 2$ implies $G_N^2 \equiv I_N \pmod 2$ ($\det G_N = 1$ in every dimension), guaranteeing involutive encoding/decoding.
2. **Systematic Information/Frozen Partition (`Eq. information`, `Eq. frozen`):** Partitioning indices into information set $\mathcal{I}$ and frozen set $\mathcal{F}$ ($\mathcal{I} \sqcup \mathcal{F} = \{0,\dots,N-1\}$) yields $x_{\mathcal{I}} = u_{\mathcal{I}} G_{\mathcal{II}} \oplus u_{\mathcal{F}} G_{\mathcal{FI}}$ and $x_{\mathcal{F}} = u_{\mathcal{I}} G_{\mathcal{IF}} \oplus u_{\mathcal{F}} G_{\mathcal{FF}}$ with exact invertibility whenever $|\mathcal{I}| + |\mathcal{F}| = N$.
3. **Mod-$r$ Polarization & Simplex Demodulation (`Eq. bombe non sys encode`, `Eq. bombe demod`):** Exact verification of generalized ring encoding $x \equiv u G_{N_r} \pmod r$ ($F$ order $r$ over $\mathbb{Z}/r\mathbb{Z}$) and soft-decision Boltzmann simplex normalization over $c \in \mathbb{Z}/r\mathbb{Z}$.
