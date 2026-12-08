# Cycle #2115 — N=2 Boundary Supersymmetry Chiral Projector Algebra (`arXiv:2612.11501`)

- **Paper:** Alfredo González Lezcano, Imtak Jeon, *N=2 supersymmetry on manifolds with boundary: Projectors and chiral density formulae*, [`arXiv:2612.11501`](https://arxiv.org/abs/2612.11501) (`hep-th`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_susy_boundary_chiral_projector.py`](./verify_susy_boundary_chiral_projector.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/SusyBoundaryChiralProjector.lean`](./lean/SusyBoundaryChiralProjector.lean)

## Verified Core Results
1. **Orthogonal Idempotent Boundary Projectors (`IntroProjector`):** Exact rational/matrix verification on $\Pi_{\pm} = \frac12 (I \pm \Gamma_{\hat n})$ for involutive $\Gamma_{\hat n}^2 = I$, confirming $\Pi_+ + \Pi_- = I$, $\Pi_+^2 = \Pi_+$, $\Pi_-^2 = \Pi_-$, and $\Pi_+ \Pi_- = \Pi_- \Pi_+ = 0$.
2. **Boundary Chiral Eigenvalue Preservation:** Exact check that any boundary spinor satisfying $\bar\varepsilon \Pi_+ = \bar\varepsilon$ lies in $\ker(\Pi_-)$ cleanly across Clifford dimensions 2 and 4.
