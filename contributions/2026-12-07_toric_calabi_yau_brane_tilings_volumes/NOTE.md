# arXiv:2612.07886 (`math.AG`, `hep-th`) — Machine Learning and Toric Calabi-Yau 3-folds: Volumes, Coamoeba and Brane Tilings

- **Title:** Machine Learning and Toric Calabi-Yau 3-folds: Volumes, Coamoeba and Brane Tilings
- **Author:** Rak-Kyeong Seong
- **arXiv ID:** `2612.07886`
- **Novelty & Cross-Repo Verification:** `OV=0` against local `frontier-knowledge-hub-msi2` (`git grep -F`) and `KB=0` against `family-kb search`.

## Core Mathematical Findings
1. **Toric Calabi-Yau Volume Minimization & Pick Geometry (`sbacka`):** A non-compact toric Calabi-Yau 3-fold $\mathcal{X}$ with Sasaki-Einstein 5-manifold base $Y$ is determined by its convex lattice toric diagram $\Delta \subset \mathbb{Z}^2$ (up to $GL(2,\mathbb{Z})$ and translations), with central charge $a \propto 1/\mathrm{Vol}_{\min}(Y)$ tying geometric $a$-maximization to Pick's lattice-polygon invariants $(I, B)$.
2. **Brane Tilings & Torus Euler Conservation (`sbackb`):** The bipartite dimer model on $T^2$ encodes gauge groups $G$ (faces), bifundamental chiral fields $n_\chi$ (edges), and superpotential monomials $n_W$ (white/black vertices) satisfying the torus Euler identity $G + n_W - n_\chi = 0$.
3. **Seiberg Duality Spider Moves on $F_0$ (`sbackb`):** For the zeroth Hirzebruch surface cone $F_0$ ($\Delta$ vertices $(\pm 1,0),(0,\pm 1)$ with $I=1, B=4$), urban renewal (spider move) maps Toric Phase I ($G=4, n_\chi=8, n_W=4$ quartic terms) to Toric Phase II ($G=4, n_\chi=12, n_W=8$ cubic terms), preserving $G + n_W = n_\chi$ and superpotential edge valence.

## Verification Artifacts
- Exact Python verifier: `verify_toric_calabi_yau_brane_tilings_volumes.py` (pure stdlib lattice/polygon verifier for $F_0$ Pick's theorem $2\,\mathrm{Area} = 2I + B - 2 = 4$, $GL(2,\mathbb{Z})$ invariance, torus brane-tiling Euler relation $G + n_W = n_\chi$ across Phases I and II and higher-$n$ spider moves, and quiver field valence accounting).
- Formal Lean 4.36.0 module: `lean/ToricCY3BraneTilings.lean` (20 constructive, zero-import, zero-axiom theorems verified remotely on `ovh-compute`).
