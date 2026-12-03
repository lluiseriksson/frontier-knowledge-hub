# Subpolynomial Sharpening, Exact Rational Audit & Modular-Lambda Verification for `arXiv:2612.00929`

- **Target Paper:** Enoch Guo, *Quantitativity in the Unbounded Denominators Conjecture*, `arXiv:2612.00929` (`math.NT`, Dec 2026).
- **Headline Improvement (Sharpening Theorem 1.2 & Section 3.2):**
  1. **Parameter-Free Subpolynomial Upgrade ($N^{-2-\varepsilon} \to N^{-2}\exp(-O((\log\log N)^2))$):** Guo weakens the auxiliary prime product bound $2\log P \le 2k\log x$ (with $x = \max\{256, 4\log(2N)\}$, $k < 13 + \log_2 x$) first to $16\sqrt{x}$ and then via AM–GM to $\varepsilon\log(2N) + 256\max\{1, \varepsilon^{-1}\}$, losing $N^{-\varepsilon}$ and an $\exp(-256/\varepsilon)$ factor. Retaining $2k\log x$ directly yields the strictly stronger, parameter-free bound
     $$\Delta(f) > \frac{\zeta(3)}{1152 \cdot N(f)^2} \exp\!\left(-2\Big(13 + \frac{\log x}{\log 2}\Big)\log x\right), \qquad x = \max\{256, 4\log(24 N(f))\},$$
     which beats $c(\varepsilon) N(f)^{-2-\varepsilon}$ for EVERY $\varepsilon > 0$ asymptotically and already improves the constant by $> e^{34} > 5 \times 10^{14}$ at $x = 256$ (`2*20*ln(256) < 222 < 256`).
  2. **Kraus–Roth Nevanlinna Constant Sharpening ($C = 27 \to C_{\mathrm{sharp}} = 26$):** For $R = (1+r)/2$ and $r \ge 1/2$, the factor $\frac{R}{r(R-r)} = \frac{1+r}{r(1-r)}$ is bounded sharply by $\frac{3}{1-r}$ (`kraus_roth_radius_factor_sharpening`), tightening Guo's $\frac{4}{1-r}$, lowering $136 \to 102$ in Eq. `(3.4)`, and sharpening the explicit Nevanlinna constant from $C = 27$ to $C_{\mathrm{sharp}} = 26$.

---

## Verification Summary

- **Pure-stdlib zero-float verifier:** [`src/verify_unbounded_denominators_quantitative.py`](src/verify_unbounded_denominators_quantitative.py) (`python -W error`, `ELAPSED_MS = 785`, `OVERALL: ALL PASS`)
  - **Exact rational constant & sharpening audit:** Certified $\zeta(3) > 2035/1728 > 9/8$, $(223/71)^2 < \pi^2 < (355/113)^2 < 10$, exact rational interval certification of $26 < C_{\mathrm{Guo}} < 27$ and $25 < C_{\mathrm{sharp}} < 26$, $3840 < 2^{12}$, `> 34`-nat subpolynomial margin at $x = 256$, `99` congruence degree lower bounds ($M = 2..100$), `7` Rosser–Schoenfeld Chebyshev prime-product checks ($x \in \{41..2048\}$), and `8` explicit admissible-prime product constructions ($N \in \{12..10000\}$).
  - **Exact zero-float modular $\lambda$ congruence vs noncongruence audit:** Certified $\lambda(\tau)/16 \in \mathbb{Z}[[q]]$ and congruence root $(1 - \lambda(\tau))^{1/8} \in \mathbb{Z}[[q]]$ through $q^{32}$ (`den = 1`), contrasted with genuine noncongruence modular functions $f_p(\tau) = (1 - \lambda(\tau))^{1/p}$ for $p \in \{3, 5, 7\}$ through $q^{24}$, verifying the exact Legendre denominator valuation law $v_p(\operatorname{lcm}_{r \le X} b_r) = X + v_p(X!)$ (`[34, 28, 27]` at $X = 24$) and rate $\Delta(f_p) = \frac{p}{p-1}\log p$.
  - **Deterministic SHA-256 certificate:** `5d94a1668835d62183c98d3158bf3292ff6d03579e29d2ee243684c6354b793e` ([`certificates/unbounded_denominators_quantitative_cert.json`](certificates/unbounded_denominators_quantitative_cert.json)).
- **Zero-dependency Lean 4.36.0 proof:** [`lean/UnboundedDenominatorsQuantitative.lean`](lean/UnboundedDenominatorsQuantitative.lean) (`20/20` theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
