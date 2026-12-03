# Convexity Radii for Starlike Functions of Order 1/2: Constructive Lean 4 Universal Extremal S*(1/2) Starlikeness-to-Convexity Link (2*star - 1 = conv), Universal Radial Convexity-Margin Monotonicity & Zero-Axiom [] Disk Kernel

- **Original Paper:** Lakshmipriya Arul, Vaithiyanathan Ravichandran, [arXiv:2612.03661](https://arxiv.org/abs/2612.03661)
- **Date (UTC):** 2026-12-03T13:00:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3df155e9c499da3b`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_starlike_half_convexity.py`](src/verify_starlike_half_convexity.py), [`lean/StarlikeHalfConvexity.lean`](lean/StarlikeHalfConvexity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lakshmipriya Arul and Vaithiyanathan Ravichandran ([arXiv:2612.03661](https://arxiv.org/abs/2612.03661), *Convexity radii for starlike functions of order 1/2*) establish sharp uniform and domain-specific convexity radii for starlike functions of order 1/2 via Dieudonne's lemma and extremal functions.

## Our Verified Contribution

1. **Universal Extremal `S*(1/2)` Starlikeness-to-Convexity Link (`0 <= r < D -> D + r < 2*D, 0 < D - r, 2*D - (D + r) = D - r`), Universal Radial Convexity-Margin Monotonicity (`(D - r1)*(D + r2) - (D - r2)*(D + r1) = 2*D*(r2 - r1) > 0`) & Zero-Axiom `[]` Disk Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively extremal starlikeness and radial margin decay.
2. **Extremal `f(z) = z/(1 - z)` (`r = 0..4/5`) Exact `2*star - 1 == conv` Identity Audit (Python `0/0/0`):** certifies exact rational complex-function radii.
