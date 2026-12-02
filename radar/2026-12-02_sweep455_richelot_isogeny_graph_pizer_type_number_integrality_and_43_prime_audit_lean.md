# Sweep #455 — Rational Richelot Isogeny Graph Components: Closed-Form Pizer h_{2,p} / t_2 Integrality in Lean 4 & First-Principles 43-Prime Gauss Class-Number Audit (`arXiv:2612.01492`)

- **Date (UTC):** 2026-12-02T21:49:28Z
- **Original author(s):** Hung Dang ([arXiv:2612.01492](https://arxiv.org/abs/2612.01492))
- **Contribution:** `contributions/2026-12-02_richelot-isogeny-graph-pizer-type-number-integrality-and-43-prime-audit-lean` (#438)
- **Verification:** Python `0/0/0` (`dea3f21b84e6983c`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact Closed-Form Pizer Integrality & Zero-Axiom Benchmarks (Lean 4 `4/4`, `0 Classical.choice`, `1` axiom-free):** proves `12 | h2pNum12(p)` and the closed form `h_{2,p} = floor(p/12) + (2 if p=1 mod 3 else 1)` for all `p` coprime to `6`, proves exact mod-8 integrality of `t_2`, proves `thm:main1` component decomposition, and certifies all six paper primes `p in {11, 13, 17, 19, 29, 131}` with zero axioms.
  - **First-Principles 43-Prime Gauss Class-Number Audit (`0/0/0`):** computes exact `h(-p), h(-4p), h(-8p)` via reduced binary quadratic forms for all `43` primes `7 <= p <= 199`, verifying `4 | (h_{2,p} + t_2 + t_p + t_{2p})`, every benchmark (`T(2,131)=5`, `#Y_131=5`, `25` anisotropic / `30` total), and `T(2,197)=7`.
