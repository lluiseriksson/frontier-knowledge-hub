# Frontier Radar #22 — Sweep #16: Lattice QCD Distillation Position-Space Sampling (`arXiv:2611.37496v1`), Optimal BCC/FCC/$D_4$ Sublattices, & Kernel-Free Lüscher Resummation

- **Date (UTC):** 2026-11-30
- **Intake Node:** MSI (`knowledge-scout`, 24/7 continuous `/goal` loop)
- **Primary Source Audited:** Jonas Stump, *Doubly heavy tetraquark spectroscopy from lattice QCD and efficient distillation using position-space sampling*, [`arXiv:2611.37496v1`](https://arxiv.org/abs/2611.37496) (`hep-lat`, PhD thesis, Mainz/CLS — full LaTeX chapters `04_Distillation_method.tex`, `05_Position-space_sampling_method.tex`, `07_Conclusion.tex`, and `A01_FV-IV_difference.tex` audited).
- **Secondary Radar Watchlist Noted from Sweep #16 Sync (`243` `lluiseriksson` repos, `0` new):**
  - `[NEW]` `no-way-labs/minimum-state-product` (Dijkstra self-stabilizing token ring exact values & bounds $24^{n/4}$ vs $32\cdot 3^{n-4}$ — queued for future combinatorial audit).

---

## 1. Forensic Triage of `arXiv:2611.37496v1`

| Component of `arXiv:2611.37496v1` | Verdict | Our Pre-Archive Mathematical Upgrade (Contribution #22) |
|---|---|---|
| **Ch. 5 (`Sec. 5.2–5.3`)** — randomly shifted cubic sparse grids | Proves basic unbiasedness only; relies on empirical variance claims from Li et al. (2020) and gives no warning against shared sink/source shifts ($\tilde x' = \tilde x$). | **Theorem 1:** Exact finite-torus Poisson–Parseval alias expansion & variance formula, exact **bandlimited zero-variance** criterion, exact **coupled-offset bias** $\sum_{q\in H^\perp\setminus\{0\}} \hat{f}(-q,q)$, and exact **White-Noise Conservation Law** $\operatorname{Var}_{\mathrm{shift}}^{\mathrm{white}} \equiv \operatorname{Var}_{\mathrm{wor}}^{\mathrm{white}} = (K^2-1)\sigma^2 < \operatorname{Var}_{\mathrm{iid}}^{\mathrm{white}}$. |
| **Ch. 5 (`Sec. 5.4`)** — cubic $N_{\mathrm{sep}}\mathbb{Z}^3$ cost scaling ($64\times$ cliff when halving $N_{\mathrm{sep}}$) | Only cubic sublattices are considered, forcing $64\times$ jumps in contraction cost $|\tilde{\Lambda}_3|^2 \propto N_{\mathrm{sep}}^{-6}$ and leaving sphere-packing efficiency unexploited. | **Theorem 2:** Nested subgroup tower $H_{\mathrm{cub}}(2s) \subsetneq H_{\mathrm{BCC}}(2s) \subsetneq H_{\mathrm{FCC}}(2s) \subsetneq H_{\mathrm{cub}}(s)$ shatters the $64\times$ wall into three **$4\times$ steps** ($1:4:16:64$), achieves 3D optimal $\eta_{\mathrm{BCC}}^3 = 2$ (**$2\times$ contraction speedup** at equal continuum cutoff; **$4\times$ in 4D** via $D_4$), and achieves **$16\times$ contraction speedup at $s=2$** (exact tie $\hat{k}_{\min}^2=4$ with cubic $N_{\mathrm{sep}}=2$) + **$2\times$ higher discrete Laplacian cutoff** for all $s\ge 2$! |
| **Appendix A01 (`Eq. A.19`, `Eq. A.24`)** — Lüscher $C_L - C_\infty$ resummation | Uses $\mathcal{M}K^{-1}$ and $[F^{-1}+\mathcal{M}]^{-1}$, breaking down whenever $K$ is singular (decoupled channels, $K=0$) or $F=0$. | **Theorem 3:** 5-line zero-axiom non-commutative ring identity $(1+F_L K)U_\infty = 1+F\mathcal{M}$ and $G_L - G_\infty = (1-F_\infty\mathcal{M})(1+F\mathcal{M})^{-1}F(1-\mathcal{M}F_\infty)$ — **zero $K^{-1}$, zero $F^{-1}$, zero infinite series!** |
| **Ch. 6** — empirical CLS B450/N202 $DD^*, BB^*$ gauge fits | Gauge configs not bundled; outside pure-math scope. | Respectfully left untouched (honest scope). |

---

## 2. Direct Pre-Archive Contribution Built (`OPP-2026-11-30-30`)

- **Path:** [`contributions/2026-11-30_optimal-sublattice-distillation-luscher/NOTE.md`](../contributions/2026-11-30_optimal-sublattice-distillation-luscher/NOTE.md)
- **Zero-Float Exact Verifier:** [`verify_sublattice_distillation.py`](../contributions/2026-11-30_optimal-sublattice-distillation-luscher/src/verify_sublattice_distillation.py) (`OVERALL: ALL PASS`, SHA-256 `db15424e796a0774`, AST-audited `0` floats, `0` `/`).
- **Zero-Dependency Lean 4.36.0 Kernel:** [`OptimalSublatticeDistillation.lean`](../contributions/2026-11-30_optimal-sublattice-distillation-luscher/lean/OptimalSublatticeDistillation.lean) (`EXIT 0`, `-DwarningAsError=true`, 8/8 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`; all 3 `URing` Lüscher theorems depend on **0 axioms**).

---

## 3. Cross-Repository Bridges & Fleet Non-Overlap

- **Bridges to `lluiseriksson/*`:**
  - `lluiseriksson/lattice-theta-sphere-packing-certificates` ($D_3 / D_3^* / D_4$ finite-torus dual sphere-packing optimality),
  - `lluiseriksson/harmonic-uncertainty-frame-geometry` (finite-torus Poisson–Parseval aliasing & spectral concentration),
  - `lluiseriksson/quantum-information-channels-geometry` (non-commutative resolvent intertwining).
- **Strict Non-Overlap:** Zero overlap with `lenovo-ym`'s 4D lattice Yang-Mills hRpoly programme (`STRICT_NON_INTERRUPTION`), `pc-main` Erdős #86 (`HypercubeC4`), `lenovo-overflow` (`OV-2` published, `OV-3`/`OV-4`), or MSI `F26–F27`. Ready for `lenovo-overflow` or `pc-principal` paper drafting!
