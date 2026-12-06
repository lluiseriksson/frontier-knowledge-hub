# Jan Hennig (arXiv:2511.02549) — The Real Cycle Class Isomorphism for Linear Schemes

- **Source:** [arXiv:2511.02549](https://arxiv.org/abs/2511.02549) (`RealCycleClassIsomorphismForLinearSchemesArxiv1.tex`)
- **Author:** Jan Hennig
- **Domain:** Real Algebraic Geometry, Motivic Cohomology & Witt Sheaves

## Core Results

1. **Intermediate Real Cycle Class Isomorphism Range (`thm: real cycle class map is isomorphism for mult -1 Pister form isomorphism`):**
   Jacobson showed the real cycle class map $H^i(X, \underline{I}^j(\mathcal{L})) \to H^i_{\mathrm{sing}}(X(\mathbb{R}), \mathbb{Z}(\mathcal{L}))$ is an isomorphism for $j \ge \dim(X) + 1$, and Hornbostel–Wendt–Xie–Zibrowius improved this to $j \ge i$ for cellular schemes ($0$-linear). For smooth $n$-linear schemes (in the sense of Jannsen and Totaro, built inductively from $\mathbb{A}^N_k$ via closed immersions and open complements in Rost–Schmid localization sequences), Hennig proves the intermediate range isomorphism for all $j \ge i + n$:
   $$H^i(X, \underline{I}^{i+n}(\mathcal{L})) \xrightarrow{\cong} \cdots \xrightarrow{\cong} H^i(X, \underline{I}^{\dim(X)+1}(\mathcal{L})) \xrightarrow{\cong} H^i_{\mathrm{sing}}(X(\mathbb{R}), \mathbb{Z}(\mathcal{L})).$$
2. **Sharpness of Lerbet's Cokernel Exponent Conjecture (Section 5):**
   Computes explicit cokernels on $\mathbb{P}^c_{\mathbb{R}} \times \mathbb{G}_m^{d-c}$, proving that the upper bound conjectured by Lerbet [Conjecture 6.6] for the exponent of the cokernel of $H^i(X, \underline{I}^i(\mathcal{L})) \to H^i_{\mathrm{sing}}(X(\mathbb{R}), \mathbb{Z}(\mathcal{L}))$ is sharp and cannot be improved.

## Verification Summary

- `verify_hennig_real_cycle_class_linear_schemes.py`: Exact Witt/fundamental-ideal arithmetic checks: verifies $I^q(\mathbb{R}) = 2^q \mathbb{Z} \subset W(\mathbb{R}) = \mathbb{Z}$, $\bar{I}^q(\mathbb{R}) = I^q(\mathbb{R})/I^{q+1}(\mathbb{R}) \cong \mathbb{Z}/2\mathbb{Z}$, exact $\langle\!\langle -1 \rangle\!\rangle = 2$ Pfister transition map doubling, cellular/linear scheme stratification inclusion-exclusion $(2^n - 1$ strata decomposition for $n$ closed irreducible linear subschemes), and Künneth cohomology rank invariants on $\mathbb{P}^c(\mathbb{R}) \times (\mathbb{R}^\times)^{d-c}$.
- `HennigRealCycleClassLinearSchemes.lean`: 20 Lean 4.36.0 theorems formalizing Hennig's threshold $j \ge i + n$, $0$-linear cellular reduction $i + 0 = i$, Rost–Schmid localization index shifts, and Pfister $2$-power inclusions $2^{q+1} \mid \dots$ bounds (zero bad axioms, zero `omega`).
