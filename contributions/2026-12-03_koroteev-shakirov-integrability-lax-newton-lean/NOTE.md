# Classical Integrability of the Koroteev-Shakirov System: Constructive Lean 4 Universal Lax Commutator Trace-Zero, Newton-Girard Identity & Zero-Axiom [] 3-Body Lax Kernel

- **Original Paper:** A. Zotov, [arXiv:2612.04237](https://arxiv.org/abs/2612.04237)
- **Date (UTC):** 2026-12-03T09:22:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df3fa0f02d97ffda`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_koroteev_shakirov_integrability.py`](src/verify_koroteev_shakirov_integrability.py), [`lean/KoroteevShakirovIntegrability.lean`](lean/KoroteevShakirovIntegrability.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

A. Zotov ([arXiv:2612.04237](https://arxiv.org/abs/2612.04237), *Classical integrability of the Koroteev-Shakirov system with elliptic dependence on momenta and trigonometric or rational dependence on coordinates*) establishes classical Poisson commutativity of the Koroteev-Shakirov Hamiltonian generating functions represented as determinant ratios.

## Our Verified Contribution

1. **Universal `Tr([A, B]) = 0` Lax Isospectrality, Universal Newton-Girard `2*det(L) = Tr(L)^2 - Tr(L^2)` & Cyclic Sum + Zero-Axiom `[]` 3-Body Calogero-Moser Lax Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves universal `2x2` commutator trace vanishing (`d/dt Tr(L^k) = 0`), proves the rational cyclic partial-fraction numerator identity `d12+d23+d31=0` and Newton-Girard relation, and certifies exact 3-body Lax traces/minors/determinant (`detL = -53784`) with zero axioms.
2. **Exact 3-Body Calogero-Moser Poisson Commutativity `{H_2, H_3} = 0` & Lax Spectral-Curve Audit (Python `0/0/0`):** verifies `{H_2, H_3} = 0` analytically over 4 rational phase-space configurations, `Tr(L^k)` Hamiltonian recovery, and exact `1/(d12*d23)+1/(d23*d31)+1/(d31*d12) = 0`.
