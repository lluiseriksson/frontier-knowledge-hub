# arXiv:2612.07573 (`math.GT`, `math.QA`) — Teichmüller TQFT Version of the 3D-Index

- **Title:** Teichmüller TQFT version of the 3D-index
- **Author:** Davide Saccardo
- **arXiv ID:** `2612.07573`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Unified $\mathbb{R} \times \mathbb{Z}$ Angled Quantum Dilogarithm (`sub:org_res`):** Extending the Garoufalidis–Kashaev state-integral framework over $\mathbb{B}_{\mathbb{T}\times\mathbb{Z}}$ with dotted real angles $\dot{\theta} \in \mathbb{R}$ and double-dotted integer angles $\ddot{\theta} \in \mathbb{Z}$ constructs one face-type (FT) TQFT and two edge-type (ET1 over $\mathbb{Z}\times\mathbb{Z}$, ET2 over $\mathbb{T}\times\mathbb{T}$) TQFTs.
2. **DGG and GK Indices as Edge-Type Specializations (`thm:1`, `thm:2`):** For a compact orientable 3-manifold $\overline{M}$ with one torus boundary ($H_2(\overline{M}, \mathbb{Z}/2\mathbb{Z})=0$, $[\mathfrak{l}]=0$ mod $2$), the ET1 invariant equals $(-q)^{\Omega(\mu,\lambda)/\pi} I_{3D}(\ddot{\mu}, \ddot{\lambda}; q^2)$ (recovering Dimofte–Gaiotto–Gukov's 3D-index via symplectic peripheral pairing $\Omega(\mu,\lambda) = \dot{\mu}\ddot{\lambda} - \dot{\lambda}\ddot{\mu}$), while ET2 matches Garoufalidis–Kashaev's meromorphic 3D-index $\mathcal{F}^{\mathrm{mer}}_{\overline{M}}(e_\mu, e_\lambda; q)$.
3. **Cohomological Face-Type Decomposition (`thm:3`):** Whenever $X$ carries a strict balanced angle structure and $H_2(M;\mathbb{Z})=0$, the FT partition function decomposes explicitly over cohomology classes $h \in H^1(M;\mathbb{Z})$ as $\mathcal{F}^{\mathrm{FT}}_{X,\theta} = \sum_{h \in H^1(M;\mathbb{Z})} \mathcal{F}^{\mathrm{ET1}}_{X,\theta_h}$.

## Verification Artifacts
- Exact Python verifier: `verify_teichmueller_tqft_3d_index.py` (pure stdlib `Fraction`/integer polynomial verifier checking bilinear skew-symmetry and $SL(2,\mathbb{Z})$-invariance of $\Omega(\mu,\lambda) = \dot{\mu}\ddot{\lambda} - \dot{\lambda}\ddot{\mu}$, exact integer angle gluing for the figure-eight knot $4_1$ two-tetrahedron triangulation, and exact truncated formal $q$-series evaluation of $(-q)^\Omega I_{\Delta}(m, e; q^2)$).
- Formal Lean 4.36.0 module: `lean/TeichmuellerTQFT3DIndex.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
