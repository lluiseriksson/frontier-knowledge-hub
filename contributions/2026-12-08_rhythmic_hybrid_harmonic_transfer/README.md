# Input-Output Identification of Rhythmic Hybrid Dynamical Systems (`arXiv:2612.11291`)

- **Cycle:** `#1878` | **Contrib:** `#18389` | **Domain:** `eess.SY` (Systems & Control / Hybrid Dynamical Systems)
- **Paper:** *Input-Output Identification of Rhythmic Hybrid Dynamical Systems via Discrete-Time Harmonic Transfer*, `arXiv:2612.11291`
- **Python Verifier:** [`verify_rhythmic_hybrid_harmonic_transfer.py`](./verify_rhythmic_hybrid_harmonic_transfer.py) (`python -W error`, exact integer/rational/cyclotomic arithmetic)
- **Lean 4.36.0 Module:** [`lean/RhythmicHybridHarmonicTransfer.lean`](./lean/RhythmicHybridHarmonicTransfer.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Section-Invariant Monodromy Spectrum (`Thm. invariance`):** Across arbitrary Poincaré sections $\Sigma_i$ of a rhythmic hybrid periodic orbit, monodromy matrices preserve all nonzero eigenvalues, their algebraic multiplicities, and Jordan block structures identically via similarity/shift relations $\operatorname{spec}_{\neq 0}(AB) = \operatorname{spec}_{\neq 0}(BA)$.
2. **Harmonic Transfer--Lifted Block Matrix Correspondence (`Thm. lift`, `Thm. liftmatrix`):** Discrete harmonic transfer matrices $H_m(z) = \frac{1}{N}\sum_{p,q=0}^{N-1} e^{-i 2\pi m p / N} z^{-(p-q)} [G(z^N)]_{pq}$ conjugate directly to lifted system transfer $G(z^N)$ via unitary DFT Kronecker blocks $F_p = F \otimes I_p$ and delay matrix $Z_p(z) = \mathrm{diag}(I_p, \dots, z^{N-1} I_p)$.
3. **Characteristic Denominator & Pole Structure (`Cor. poles`):** All harmonic components $H_m(z) = \mathcal{N}_m(z) / a(z^N)$ share the period-$N$ lifted characteristic polynomial $a(\zeta) = \prod_{i=1}^{n_*} (\zeta - \lambda_i)$.
