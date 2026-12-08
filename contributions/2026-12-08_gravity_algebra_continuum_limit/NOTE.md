# Cycle #1462 — How to Take the Continuum Limit of a Gravity Algebra

- **Source:** [arXiv:2612.07888](https://arxiv.org/abs/2612.07888) (`hep-th` / `math.OA`, `main.tex`)
- **Authors:** Chris Akers, Mudassir Moosa, Johannes Reinking (University of Colorado Boulder)
- **Domain:** Algebraic QFT / Holographic Gravity Algebras & Type $\mathrm{II}_\infty$ Crossed Products

## Core Exact Theorems Verified
1. **Center Non-Preservation via Area-Modular Shift (Section 4.3):** Finite-cutoff subregion algebras $\mathcal{A}_N = \{a_N, e^{it\hat x}\}''$ have non-trivial center $\mathcal{Z}(\mathcal{A}_N) = L^\infty(\mathbb{R})_{\hat x}$. Under the embedding $\gamma_N(f(\hat x)) = f(\hat x + K_{(N+1)})$, an operator central at cutoff $N$ fails to commute with new left-qubit flip $b = |0\rangle\langle 1|$ at cutoff $N+1$ whenever $\kappa_0^{(N+1)} \neq \kappa_1^{(N+1)}$ ($\lambda_{N+1} \neq 0$), destroying the center in the limit.
2. **Dressed Coordinate & Inductive Hilbert Space (Theorem 4.1):** Defining $\hat q_N = \hat x + K_N$ yields compatible isometric maps $F_{N+1} \circ \iota_N = F_N$ converging to a unitary isomorphism $F : \mathcal{H} \xrightarrow{\sim} \mathcal{H}_\Omega \otimes L^2(\mathbb{R})_q$.
3. **Emergence of Type $\mathrm{II}_\infty$ Crossed Product Factor (Theorem 4.2):** Under $F$, the local generators become $F[a_N]F^{-1} = e^{-i L \hat p}[a_N]_1 e^{i L \hat p}$ and $F[e^{it\hat q_N}]F^{-1} = e^{it\hat q}$, establishing exact equality between the inductive-limit algebra $\mathcal{A}$ and the crossed-product factor $\mathcal{A}_\rtimes$.
4. **Selection of Unique Crossed-Product Trace (Proposition 5.2 & Theorem 5.4):** The exponential finite-level traces $\tau_N(\hat a) = \langle \Phi_N|\langle 0|_p e^{\hat q_N/2} \hat a e^{\hat q_N/2}|0\rangle_p|\Phi_N\rangle = \int_{\mathbb{R}} dx\, e^x \operatorname{Tr}_{\mathcal{Q}_{\ell,N}} a(x)$ are exactly $N$-independent under $\gamma_{NL}$, converging to the unique faithful normal semifinite Type $\mathrm{II}_\infty$ trace $\tau_\rtimes$ and producing cutoff-independent generalized entropy.
