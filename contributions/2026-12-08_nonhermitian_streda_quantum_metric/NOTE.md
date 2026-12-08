# Cycle #1460 — Quantum Geometry from Non-Hermitian Gauge Fields: Středa-Type Relation for the Quantum Metric

- **Source:** [arXiv:2612.07854](https://arxiv.org/abs/2612.07854) (`cond-mat.mes-hall`, `PRL_main_SupMat_refs.tex`)
- **Authors:** Nathan Goldman, Baptiste Bermond (LKB, Collège de France / ENS-PSL / ULB)
- **Domain:** Topological & Geometric Quantum Matter / Non-Hermitian Response Theory

## Core Exact Theorems Verified
1. **Non-Unitary Similarity Transformation (Eq. 5–7):** A curl-free imaginary gauge field $\boldsymbol{\kappa} = \lambda \nabla w$ transforms $\hat H \mapsto \hat H_\lambda = e^{\lambda \hat N_w}\hat H e^{-\lambda \hat N_w}$ ($\hat N_w = \sum_{\mathbf r} w(\mathbf r)\hat n_{\mathbf r}$), leaving the spectrum invariant while evolving right eigenstates to $|\Psi_R\rangle = e^{\lambda \hat N_w}|\Psi_0\rangle$.
2. **Exact Right-State Covariance Response (Eq. 8–9):** For any observable $\hat O$ commuting with $\hat N_w$,
   $$\left.\frac{\partial \langle \hat O \rangle_R}{\partial \lambda}\right|_{\lambda=0} = 2\,\mathrm{Cov}(\hat O, \hat N_w),$$
   which holds identically for interacting many-body ground states.
3. **Středa-Type Relation for the Quantum Metric (Eq. 2–3, 14):** Choosing a uniform imaginary field $\boldsymbol{\kappa}$ or slow bulk probe gives $\partial P_R^a / \partial \kappa^b = 2\bar g_{ab}$ and local density redistribution $\delta n_R = -2\bar g_{ab}\,\partial_a \kappa^b = -\partial_a \delta P_R^a$ with zero net particle creation ($\sum_{\mathbf r} \delta n_R(\mathbf r) = 0$).
4. **Unified QGT Linear-Response Selection (Eq. 16–18):** Under the quantum geometric tensor $\bar Q_{ab} = \bar g_{ab} - \frac{i}{2}\bar\Omega_{ab}$, real coupling $-\hat K_{\mathbf A}$ selects $-2\,\mathrm{Im}\,\bar Q_{ab} = \bar\Omega_{ab}$ whereas imaginary coupling $+i\hat K_{\boldsymbol{\kappa}}$ selects $+2\,\mathrm{Re}\,\bar Q_{ab} = 2\bar g_{ab}$, subject to the topological trace bound $\mathrm{Tr}\,\bar g \ge |C|/(2\pi)$ and zero quantized pumping ($\Delta \kappa^b = 0$).
