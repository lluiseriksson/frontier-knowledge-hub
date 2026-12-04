# Cycle #407: arXiv:2612.05072 — Subleading Fisher Spectrum Across Thermal Phase Transitions

- **Paper:** *Reorganization of the Subleading Spectrum of Collective Fluctuations across Thermal Phase Transitions* ([arXiv:2612.05072](https://arxiv.org/abs/2612.05072))
- **Category:** `cond-mat.stat-mech`
- **Target Score:** Cycle #407 **7,100 Milestone** (`7,100 / 7,100` cumulative constructive Lean 4.36.0 theorems)

## 1. Exact Mathematical Claims Audited & Verified
1. **Exact Periodic $3 \times 3$ Ising Fisher Spectrum (`g_{ij} = \langle s_i s_j \rangle - \langle s_i \rangle \langle s_j \rangle`):**
   Evaluated in pure `fractions.Fraction` over all $2^9 = 512$ spin configurations using $\cos(2\pi/3) = -1/2$ across couplings $t \in \{0, 1/5, 2/5, 3/5, 4/5, 9/10\}$:
   - $t = 0$: uniform weights $w_0 = w_A = w_B = 1/9$, zero gap $w_A - w_B = 0$.
   - $t = 1/5$: $w_0 = 14840201/49691529$, $w_A = 5404736/49691529$, $w_B = 3308096/49691529$, $w_A - w_B = 232960/5521281$.
   - $t = 2/5$: $w_0 = 66757849/85535881$ ($>78\%$), $w_A - w_B = 1338930/85535881$.
   - $t = 3/5$: $w_0 = 154459531/157427019$ ($>98\%$), $w_A - w_B = 12920/17491891$.
   - $t = 4/5$: $w_0 = 9937521401/9943255089$ ($>99.94\%$), $w_A - w_B = 5740/1104806121$.
   - $t = 9/10$: $w_0 = 77815113721201/77817266478369$, $w_A - w_B = 494130/8646362942041 < 6 \times 10^{-8}$.
   Exact Gram-covariance trace duality verified at every parameter point (`gram_cov_trace_duality_ok: true`).

2. **$D_4$ Brillouin-Zone Orbit Classification:**
   Confirmed exact orbit histograms for square lattices $L \in \{8, 16, 32, 64\}$ matching the closed-form identity:
   - Orbit size histogram $(1, 2, 4, 8)$ gives $(2, 1, 9, 3)$ for $L=8$ (total 15 orbits, $64$ modes), $(2, 1, 21, 21)$ for $L=16$ (45 orbits, $256$ modes), $(2, 1, 45, 105)$ for $L=32$ (153 orbits, $1024$ modes), and $(2, 1, 93, 465)$ for $L=64$ (561 orbits, $4096$ modes).
   - Size-8 orbits reach $465/561 > 80\%$ of distinct orbits and $>90\%$ of total modes ($465 \times 8 = 3720 / 4096$) by $L = 64$.

3. **Telescoping Subleading Entropy & Finite-Sample Crossover (`eq:Hg`, `eq:crossover`):**
   - Exact rational lower bound for the KL subleading entropy drop exceeds $54/100$ (`82273636864710894031887718217227 / 149777383183023418997160384921600`).
   - Verified Marchenko-Pastur sampling floor $1/\sqrt{5000} < 71/5000 = 0.0142 \ll r_4 = 0.452$, cleanly separating genuine $D_4$ spectral-band crossings from finite-$M$ noise.

## 2. Verification Artifacts
- [verify_fisher_spectrum_ising.py](verify_fisher_spectrum_ising.py): pure-stdlib zero-float rational verifier (`OVERALL: ALL PASS`, `CERT_SHA256 = eeb58003f2d211a4988a0987c4de103fc6a094cfb7c18deac8bfabe822c0968b`).
- [FisherSpectrumIsing.lean](FisherSpectrumIsing.lean): 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
- [cert_fisher_spectrum_ising.json](cert_fisher_spectrum_ising.json): canonical machine-checkable certificate.
