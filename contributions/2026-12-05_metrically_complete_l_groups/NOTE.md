# arXiv:2611.41311 — An Equational Axiomatisation of Metrically Complete Lattice-Ordered Groups

- **Authors**: Marco Abbadini (UCLouvain), Vincenzo Marra (Universita degli Studi di Milano), Luca Spada (Universita di Salerno)
- **arXiv ID**: `2611.41311` (math.LO / math.GR; MSC 2020: `06F20, 06D35, 03G20, 08B05, 18C05, 08A65`)
- **Contribution Directory**: `contributions/2026-12-05_metrically_complete_l_groups/`
- **Lean Theorems Added**: `20` (cumulative MSI hub total: `8,840`, zero `sorry`, zero warnings, zero `Classical.choice`/`Quot.sound`)

## Core Results Verified
1. **Categorical Equivalences ($\CMV \cong \cMV \simeq \cG$)**: By Mundici's equivalence $\Gamma$, Archimedean unital Abelian $\ell$-groups correspond to semisimple MV-algebras, and metric completeness with respect to the order-unit norm corresponds to metric completeness under Chang distance $\dMV(x,y) = \normMV{\cha(x,y)}$. Adding a single countably infinite limit operation $\gamma \colon A^{\Npos} \to A$ produces a variety $\CMV$ isomorphic to $\cMV$.
2. **Fast Regularization $\rho_n$ & Truncation Terms $\theta_n$**: Using MV-terms $\theta_n(x) = x \land \neg([2^{n+1}-1]x)$ ($\preceq 1/2^{n+1}$) and $\rho_{n+1}(x_1,\dots,x_{n+1}) = (\rho_n(x_1,\dots,x_n) \oplus \theta_n(x_{n+1}\ominus x_n)) \ominus \theta_n(x_n\ominus x_{n+1})$, every sequence $(a_n)$ is mapped to an MV-fast sequence $\succ{\rho(a)}$ (`d <= 1/2^{n+1}`), while fast sequences are fixed (`\rho_n(a) = a_n`).
3. **Finite Equational Axiomatisation `(B1)-(B6)`**: Reduces the infinitely many approximation axioms to 6 equations: `(B1)` constant idempotence $\gamma(x,x,\dots)=x$, `(B2)` $\gamma(\theta_1(x),\theta_2(x),\dots)=0$, `(B3)` half-error $\cha(\gamma(\succ{x}),x_1)^{\odot 2}=0$, `(B4)-(B5)` shifted $2$-Lipschitz doubling (`s(x)=x\oplus x`, `p(x)=x\odot x`), and `(B6)` regularization invariance $\gamma(\succ{x}) = \gamma(\succ{\rho(x)})$.
4. **Dyadic Separating Terms $T_n$ & Free Object / Impossibility**: $T_n$ realizes all piecewise-linear ramps $f_{n,k}$ ($k<2^n$) on $[0,1]$, separating any $a,b$ with $|a-b|>1/2^{n-1}$ by `[k/2^n, (k+1)/2^n]`. Free $\CMV$-algebras are algebras of denominator-decreasing continuous `a`-maps, and neither $\cG$ nor $\cMV$ is equivalent to any elementary class or $\ISP$-class of finitary algebras.

## Independent Computational & Formal Audit
- **Zero-Float Exact Rational Verifier (`verify_metrically_complete_l_groups.py`)**:
  - Audits `(MV1)-(MV4)`, cancellation identity, and $2$-Lipschitz bounds `c([2]a,[2]b) \le [2]c(a,b)` & `c(a\odot a, b\odot b) \le [2]c(a,b)` over exact rational MV-algebras in $[0,1]\cap\Q$.
  - Verifies $\theta_n(a) \preceq 1/2^{n+1}$, $\theta_n(a)=a \iff a \le 1/2^{n+1}$, fastness of $\rho(a)$ on oscillating rational sequences, and fixed-point exactness $\rho_n(a)=a_n$ on fast sequences.
  - Evaluates all $T_n$ ($n=0..4$) piecewise-linear ramps $f_{n,k}$, constructs separating dyadic witnesses whenever $|a-b|>1/2^{n-1}$, verifies `(B1)-(B6)`, and confirms denominator-divisibility invariance across MV operations.
- **Constructive Lean 4.36.0 (`MetricallyCompleteLGroups.lean`)**:
  - 20 constructive theorems formalizing MV-axioms, De Morgan duality, the cancellation identity, Chang distance pseudometric laws, geometric Cauchy tail sums, $\theta_n$ rewrite equivalence, $\rho$-fast step & fixed-point laws, $2$-Lipschitz bounds for `s` and `p`, dyadic separating interval witnesses, and the `(B3)` half-radius identity.
