# Rational Richelot Isogeny Graph Components: Closed-Form Pizer h_{2,p} / t_2 Integrality in Lean 4 & First-Principles 43-Prime Gauss Class-Number Audit

- **Original Paper:** Hung Dang, [arXiv:2612.01492](https://arxiv.org/abs/2612.01492)
- **Date (UTC):** 2026-12-02T21:49:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dea3f21b84e6983c`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Files:** [`src/verify_richelot_pizer_components.py`](src/verify_richelot_pizer_components.py), [`lean/RichelotPizerComponents.lean`](lean/RichelotPizerComponents.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hung Dang ([arXiv:2612.01492](https://arxiv.org/abs/2612.01492), *Connected components of the rational Richelot isogeny graph of superspecial abelian surfaces over a prime field*) proves Theorem `thm:main1` (component count `#Y_p * (1 + T(2,p))` for `p != 7 mod 8` and `#Y_p` for `p = 7 mod 8`) and evaluates the Eichler-order class number `h_{2,p}` and type number `T(2,p) = (h_{2,p} + t_2 + t_p + t_{2p}) / 4` via Proposition `prop:pizer`, reporting `T(2,p) = 1, 2, 2, 2, 2` for `p = 11, 13, 17, 19, 29` and `T(2, 131) = 5` (`25` anisotropic components).

## Our Verified Contribution

1. **Exact Closed-Form Simplification & Integrality of `h_{2,p}` and `t_2` (Lean 4):** Proves unconditionally for EVERY natural number `p` coprime to `6` that the cleared-denominator numerator `(p+1) + 3(1+(-4/p)) + 8(1+(-3/p))` is divisible by `12` and simplifies identically to `12 * (floor(p/12) + (if p = 1 mod 3 then 2 else 1))`, and proves `2 | (1+(-4/p)) + (1+(-8/p))` with exact mod-8 classification `t_2 in {2, 1, 1, 0}` for EVERY odd `p`.
2. **Zero-Axiom Benchmark Certificate (Lean 4):** Certifies all six paper primes `p in {11, 13, 17, 19, 29, 131}` and the `p = 131` component counts (`#Y_131 = 5, T(2,131) = 5, #C_an = 25, total = 30`).
3. **First-Principles 43-Prime Gauss Reduced-Form Audit (Python `0/0/0`):** Computes exact imaginary-quadratic class numbers `h(-p), h(-4p), h(-8p)` from primitive reduced binary quadratic forms for ALL `43` primes `7 <= p <= 199`, confirming `2 | h(-4p)`, `2 | h(-8p)`, and exact `4 | (h_{2,p} + t_2 + t_p + t_{2p})` for all `31` primes `p != 7 mod 8` up to `p = 197` (`T(2,197) = 7`).
