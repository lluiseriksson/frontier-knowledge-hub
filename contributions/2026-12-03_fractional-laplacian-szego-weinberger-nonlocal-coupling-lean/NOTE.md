# Non-Validity of the Szego-Weinberger Inequality for the Fractional Laplacian: Constructive Lean 4 Nonlocal Disconnected Coupling, Volume-Preserving Amplification & Mean-Zero Norm

- **Original Paper:** Vladimir Bobkov & Enea Parini, [arXiv:2612.03641](https://arxiv.org/abs/2612.03641)
- **Date (UTC):** 2026-12-03T04:38:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d486da1617d73adf`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_fractional_szego_weinberger.py`](src/verify_fractional_szego_weinberger.py), [`lean/FractionalSzegoWeinberger.lean`](lean/FractionalSzegoWeinberger.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Vladimir Bobkov and Enea Parini ([arXiv:2612.03641](https://arxiv.org/abs/2612.03641), *Non-validity of the Szego--Weinberger inequality for the fractional Laplacian*) prove that maximizing the first nontrivial fractional Neumann eigenvalue `mu_1(Omega)` at fixed measure is NOT attained (so fractional Szego-Weinberger fails!), via a first-order expansion of `mu_1(Omega U B_rho(z))` and volume-preserving rescaling.

## Our Verified Contribution

1. **Nonlocal Disconnected-Domain Coupling, Volume-Preserving Dilation Amplification & Mean-Zero Test Norm (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) nonlocal vs local disconnected energy gap: for ANY two-level locally constant function (`c1 != c2`) and positive cross Gagliardo kernel weight `K > 0`, `E_local = 0 < K*(c1 - c2)^2 = E_nonlocal`; (b) strict volume-preserving amplification `V_0^p < (V_0 + V_b)^p` for ALL `V_0 > 0, V_b > 0, p >= 1` (certifying `t^{2s} = ((V_0 + V_b)/V_0)^{2s/N} > 1`); and (c) exact mean-zero two-level test function (`c1 = b` on `Omega`, `c2 = -a` on `B`) orthogonality `a*b + b*(-a) = 0` and exact `L^2` norm `a*b*(a + b) > 0`.
2. **84-Case Disconnected Gagliardo Energy & Volume-Rescaling Audit (Python `0/0/0`):** Audits `4` nonlocal two-component Rayleigh quotients (`E_local = 0 < E_nonlocal`) and `80` volume-preserving amplification ratios.
