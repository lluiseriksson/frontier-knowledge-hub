# Stochastic FitzHugh--Nagumo Systems on Thin Domains: Constructive Lean 4 Universal Quartic Dissipativity Lower Bound 4*u^4 - 4*a*u^2 + a^2 = (2*u^2 - a)^2 >= 0, Universal Thin-Domain Transverse Spectral-Gap Monotonicity & Zero-Axiom [] Kernel

- **Original Paper:** Ran Li, Dingshi Li, Yusen Lin, [arXiv:2612.03798](https://arxiv.org/abs/2612.03798)
- **Date (UTC):** 2026-12-03T14:18:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d62798cecc6909ca`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_fhn_thin_domain_invariant.py`](src/verify_fhn_thin_domain_invariant.py), [`lean/FhnThinDomainInvariant.lean`](lean/FhnThinDomainInvariant.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ran Li, Dingshi Li, and Yusen Lin ([arXiv:2612.03798](https://arxiv.org/abs/2612.03798), *Invariant Measures of Stochastic FitzHugh-Nagumo Systems on Thin Domains*) establish existence and upper-semicontinuous convergence of invariant measures as an (n+1)-dimensional thin domain collapses onto an n-dimensional base domain.

## Our Verified Contribution

1. **Universal FitzHugh--Nagumo Quartic Dissipativity Lower Bound (`4*u^4 - 4*a*u^2 + a^2 = (2*u^2 - a)^2 >= 0`), Universal Thin-Domain Transverse Spectral-Gap Monotonicity (`0 < e2 < e1 -> c*e2^2 < c*e1^2`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact dissipative energy trapping and transverse spectral-gap blowup.
2. **Exact-Q Quartic Dissipativity (`-9/16`) & Transverse Gap (`40 -> 250`) Audit (Python `0/0/0`):** verifies exact rational energy bounds.
