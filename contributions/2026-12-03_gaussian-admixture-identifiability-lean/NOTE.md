# Geometry of Latent Recovery in Gaussian Admixture Models: Constructive Lean 4 Universal 2-Topic Mixing-Proportion Identifiability (th1 != th2), Universal Simplex Convex-Hull Enclosure & Zero-Axiom [] Coalescence Kernel

- **Original Paper:** Viet Nguyen, Nhat Ho, [arXiv:2612.03267](https://arxiv.org/abs/2612.03267)
- **Date (UTC):** 2026-12-03T12:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f2de0f66c1347111`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gaussian_admixture_identifiability.py`](src/verify_gaussian_admixture_identifiability.py), [`lean/GaussianAdmixtureIdentifiability.lean`](lean/GaussianAdmixtureIdentifiability.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Viet Nguyen and Nhat Ho ([arXiv:2612.03267](https://arxiv.org/abs/2612.03267), *The Geometry of Latent Recovery in Gaussian Admixture Models*) analyze latent-topic recovery geometry and coalescing-topic estimation rates in Gaussian admixture models.

## Our Verified Contribution

1. **Universal 2-Topic Admixture Proportion Identifiability (`th1 != th2 -> mu(p1) = mu(p2) -> p1 = p2`) & Exact Linear Scaling `mu(p1) - mu(p2) = (p1 - p2)*(th1 - th2)`, Universal Simplex Convex-Hull Enclosure (`D*th1 <= mu(p) <= D*th2`) & Zero-Axiom `[]` Separated-vs-Coalescing Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively latent mixing identifiability and coalescing degeneracy.
2. **5-Point Proportion Recovery & Coalescing-Topic Linear Separation Audit (Python `0/0/0`):** certifies exact rational admixture geometry.
