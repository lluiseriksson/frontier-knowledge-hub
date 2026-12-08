# Optimal Bounds for the Complex Paulsen Problem (`arXiv:2612.11269`)

- **Cycle:** `#1880` | **Contrib:** `#18391` | **Domain:** `math.FA` (Functional Analysis & Frame Theory)
- **Paper:** *Optimal bounds for the complex Paulsen problem*, `arXiv:2612.11269`
- **Python Verifier:** [`verify_complex_paulsen_optimal_bounds.py`](./verify_complex_paulsen_optimal_bounds.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/ComplexPaulsenOptimalBounds.lean`](./lean/ComplexPaulsenOptimalBounds.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Optimal Linear Scaling Bounds (`Thm. main`, `Prop. known`):** For all $n > d$ and $0 \le \varepsilon < 1$, the complex Paulsen distance satisfies $p_{d,n}(\varepsilon) \le 3\varepsilon d$; whenever $\gcd(d,n) > 1$ and $\varepsilon \le \frac{n}{d} - 1$, it obeys the matching linear lower bound $p_{d,n}(\varepsilon) \ge \frac{1}{6}\varepsilon d$ (in contrast to $\Theta(\varepsilon^2)$ when $\gcd(d,n)=1$ or $d=n$).
2. **Orbit Normal Space Characterization (`Lem. normal`, `Lem. orientation`):** For $A \in \mathbb{C}^{d\times n}$, the real normal space $N_A = \{Y : A Y^* = Y A^*,\ \operatorname{Im}(a_j^* y_j) = 0\}$ intersects every unitary/phase orbit $G \cdot Y_0$.
3. **High-Redundancy Tightening (`Thm. redundant`):** When $n \ge 2d$, equal-norm approximations achieve Frobenius error $\|Z - X\|_F^2 \le 2d\left(1 - (1+\varepsilon)^{-1/2}\right)$, bounded cleanly above by $d\varepsilon$ via rational square-conjugate certificates.
