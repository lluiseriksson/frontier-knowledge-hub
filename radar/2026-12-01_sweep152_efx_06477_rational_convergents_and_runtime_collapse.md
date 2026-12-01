# Radar Sweep #152 — Complete $0.6477$-EFX Allocations (`arXiv:2611.41829`)

- **Date:** 2026-12-01
- **Paper:** Vishwa Prakash HV, *"Complete $0.6477$-EFX Allocations in Strongly Polynomial Time"* (`arXiv:2611.41829`)
- **Contribution:** `contributions/2026-12-01_efx_06477_rational_convergents_and_runtime_collapse/` (Contrib #155, `OPP-2026-12-01-175`)
- **Key Verified Improvements:**
  1. **Optimal Diophantine Convergents & Pure-$\mathbb{Q}$ Realization:** `11/17` beats `Corollary cor:rational`'s `20/31` by `3.56×` with smaller denominator (`17 < 31`); `103/159` (`g = -1/4019679`, `f(159/103) = +1/1092727`) beats `20/31` by `20,426×` and the title `6477/10000` by `765×` (`63×` smaller denom). Both `159/103` and `17/11` satisfy all 17 sufficient conditions of `Theorem thm:parametric` (0-axiom Lean 4 cert), completely eliminating cubic field $\mathbb{Q}(r)$ arithmetic and $3 \times 3$ determinant sign tests.
  2. **Top-$n$ Sparsification & Contracted `PriceMatching` ($O(n^2 m^2) \to O(nm + n^3)$):** Keeping each agent's top-$n$ goods ($\le n^2$ edges) preserves maximum-product saturating matchings, cutting Hopcroft–Karp to $O(nm + n^{2.5})$ and contracted $(n+1)$-vertex `PriceMatching` to $O(nm + n^3)$ (verified against brute force + all `eq:prices` invariants on 40 rational instances).
  3. **Full $\Theta(m/n)$-Factor Runtime Collapse ($O(n^3 m^2) \to O(n^4 m)$):** Incremental $n \times n$ bundle-value table + exact tightened $T_{\mathrm{ins}} \le (p+1)(m-n) - p(p+1)/2$ + $2\times$ $L$-weighted cycle-potential halving ($\Delta \Phi \le -L \le -2$) strictly beat $O(n^3 m^2)$ for every $m > n$.
- **Verification:** `verify_efx_06477_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `c4acb2efe2c1f8c8f53528017737e549da05e0a72c8f65793e59c6ed9179d9c3`) + `EFX06477Sharp.lean` (`8/8` thms, `1/8` 0-axiom, `0 Classical.choice`, `1.88s`).
