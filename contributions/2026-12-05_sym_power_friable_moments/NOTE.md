# Moments of Symmetric-Power Coefficients at Powers of Friable Integers (arXiv:2611.40553)

- **Source:** Nanxiang Wang, *Moments of Symmetric-Power Coefficients at Powers of Friable Integers*, [arXiv:2611.40553](https://arxiv.org/abs/2611.40553).
- **Domain:** Analytic Number Theory / Automorphic Forms & Representation Plethysms

## Core Technical Mechanism
1. **Plethysm Moment Index & Gaussian Binomial Reciprocity (`lem:representation`, `eq:gaussian-index`):** For normalized cuspidal Hecke eigenform $f$, the $\ell$-th moment of $\lambda_{\mathrm{Sym}^j f}(p^k)$ has prime-mean parameter $\kappa_{j,k,\ell} = [z^0] Q_{j,k}(z)^\ell - [z^2] Q_{j,k}(z)^\ell = [q^{jk\ell/2}] \mathcal{G}_{j,k}(q)^\ell - [q^{jk\ell/2 - 1}] \mathcal{G}_{j,k}(q)^\ell$, bounded by $0 \le \kappa_{j,k,\ell} \le D = \binom{j+k}{j}^\ell$. Diagram conjugation $\mathcal{G}_{j,k}(q) = \mathcal{G}_{k,j}(q)$ enforces Hermite reciprocity $\kappa_{j,k,\ell} = \kappa_{k,j,\ell}$.
2. **Closed-Form Families (`eq:indices-a`-`eq:indices-c`, `eq:symmetric-square-decomposition`):** $\mathrm{SL}_2(\mathbb{C})$ character orthogonality yields $\kappa_{j,1,2} = \kappa_{1,k,2} = 1$, $\kappa_{j,1,4} = j+1$, $\kappa_{1,k,4} = k+1$, $\kappa_{j,2,2} = \lfloor j/2 \rfloor + 1$ via $\mathrm{Sym}^2(V_j) \simeq \bigoplus_{r=0}^{\lfloor j/2 \rfloor} V_{2j-4r}$, and Catalan numbers $\kappa_{1,1,2r} = \frac{1}{r+1}\binom{2r}{r}$ for non-CM forms vs. $\kappa_{\mathrm{CM},2r} = \frac{1}{2}\binom{2r}{r}$ for CM newforms.
3. **Exact Plethysm Table & Two Nonvanishing Odd Moments (`tab:indices`, `cor:odd`):** Exact Laurent expansions verify `W_{2,2} = V_4 + V_0`, `W_{2,3} = V_6 + V_2`, `W_{3,3} = V_9 + V_5 + V_3`, producing Table 1 values including $\kappa_{2,2,1}=1$, $\kappa_{2,1,3}=1$, $\kappa_{2,2,4}=16$, $\kappa_{2,3,4}=44$, $\kappa_{3,3,4}=300$.
4. **CM vs Non-CM Friable Exponent Thresholds (`thm:even`, `thm:signed`, `thm:cm`):** Non-CM even moments hold for $y \ge \exp\{A(\log\log x)^2\}$ and signed positive-mean moments for $y \ge \exp\{A(\log x \log\log x)^{2/3}\}$; CM newform even moments hold down to $y \ge \exp\{(\log\log x)^{5/3+\varepsilon}\}$ and odd moments achieve $\exp(-c\omega_{\mathrm{CM}}(y))$ cancellation for $y \ge \exp\{A(\log x)^{5/8}(\log\log x)^{3/4}\}$ ($5/8 < 2/3$, gap $1/24$).

## Files
- `verify_sym_power_friable_moments.py`: zero-float exact polynomial arithmetic over $\mathbb{Z}$ checking Laurent plethysms $Q_{j,k}(z)$, Gaussian polynomials $\mathcal{G}_{j,k}(q)$, Hermite reciprocity, Table 1 entries up to $\kappa_{3,3,4}=300$, Catalan/CM indices, and $\mathrm{Sym}^2(V_j)$ decompositions.
- `SymPowerFriableMoments.lean`: 20 kernel-checked theorems in Lean 4 (zero `omega`, zero bad axioms).
