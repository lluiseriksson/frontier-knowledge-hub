# Stability Windows for Elliptic Maxwell Rings: Constructive Lean 4 Universal Kepler Perihelion-Aphelion Law, Terminal Mode floor(n/2) Bounds & Zero-Axiom [] Alternating-Mode Kernel

- **Original Paper:** Xijun Hu & Li Wu, [arXiv:2612.04226](https://arxiv.org/abs/2612.04226)
- **Date (UTC):** 2026-12-03T09:22:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1a028f68c2d346ee`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_elliptic_maxwell_ring_stability.py`](src/verify_elliptic_maxwell_ring_stability.py), [`lean/EllipticMaxwellRingStability.lean`](lean/EllipticMaxwellRingStability.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xijun Hu and Li Wu ([arXiv:2612.04226](https://arxiv.org/abs/2612.04226), *Mass thresholds and near-circular stability windows for elliptic Maxwell rings*) prove that for every `n >= 8` and `0 < e < 1`, the terminal spatial mode `floor(n/2)` sets the lower endpoint `b_n(e)` of the large-mass stability interval and resolve the singular circular-to-elliptic transition.

## Our Verified Contribution

1. **Universal Kepler Perihelion-Aphelion Product Law, Universal `n >= 8` Terminal Mode `floor(n/2)` Bounds & Zero-Axiom `[]` Alternating-Mode Zero-COM Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves `(D-e)(D+e) = D^2 - e^2` and `(D-e)+(D+e) = 2D`, proves `4 <= n/2` and `2*(n/2) <= n < 2*(n/2+1)` for all `n >= 8`, and certifies zero center-of-mass shift for the alternating terminal mode across even rings `n=8..20`.
2. **Exact Kepler Harmonic-Mean Semi-Latus Rectum, Terminal Mode & Chord-Sum `2n` Audit (Python `0/0/0`):** verifies exact rational Kepler orbits across 9 eccentricities, alternating terminal modes `n=8..24`, and unit-circle squared chord sum `2n`.
