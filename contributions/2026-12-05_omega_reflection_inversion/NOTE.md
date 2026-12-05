# arXiv:2611.41676 — Inverting $\omega$-Model Reflection

- **Author**: Koshiro Ichikawa (Nagoya University)
- **arXiv ID**: `2611.41676` (math.LO; MSC 2020: `03F35, 03B30, 03F40, 03D55`)
- **Contribution Directory**: `contributions/2026-12-05_omega_reflection_inversion/`
- **Lean Theorems Added**: `20` (cumulative MSI hub total: `8,800`, zero `sorry`, zero warnings, zero `Classical.choice`/`Quot.sound`)

## Core Results Verified
1. **$\omega$-Provability FGH Theorem & Cone Above $\mathsf{ATR}_0$ (`thm:A`, `thm:fgh`)**: Using well-ordering witness comparison ($\sigma \preccurlyeq \tau$ and $\sigma \prec \tau$ on Kleene normal forms $\exists X\mathsf{WO}(L_X)$) for the $\Sigma^1_2$ $\omega$-provability predicate $\Box \rho$ ($\omega\mathsf{Prv}(\mathsf{ACA}_0, \ulcorner\rho\urcorner)$), a primitive recursive function $\varphi \mapsto \eta_\varphi$ produces $\Pi^1_2$-sentences such that $\mathsf{ACA}_0 \vdash \omega\mathsf{RFN}(\mathsf{ACA}_0+\eta_\varphi) \to \varphi$ and $\mathsf{ATR}_0 \vdash \varphi \to \omega\mathsf{RFN}(\mathsf{ACA}_0+\eta_\varphi)$. Hence $\omega$-model reflection is invertible on the cone above $\mathsf{ATR}_0$.
2. **Closure Under $\Sigma^1_1$-Choice / Parameterized $\Pi^1_3$-Reflection Rule (`thm:B`, `cor:necessary`, `cor:cons`)**: Any theory $S = \mathsf{ACA}_0 + \omega\mathsf{RFN}(T)$ is closed under the rule from $\forall Z\forall n\exists Y\,\varphi(n,Y,Z)$ to $\forall Z\exists\mathcal{M}(Z\in\mathcal{M} \land \mathcal{M}\models T + \forall n\exists Y\,\varphi(n,Y,Z))$ and hence to $\Sigma^1_1\text{-}\mathsf{AC}_0$ ($\forall Z\exists W\forall n\,\varphi(n,(W)_n,Z)$), making $S + \Sigma^1_1\text{-}\mathsf{AC}_0$ $\Pi^1_2$-conservative over $S$.
3. **Obstruction Below $\mathsf{HYP}$ (`prop:HYP`, `prop:IF`, `cor:examples`)**: Every cone above a $\Pi^1_2$-sentence $\chi$ satisfied in $\mathrm{HYP}$ fails to invert $\omega$-model reflection, covering $\mathsf{ACA}_0^+$, $\Pi^0_\beta\text{-}\mathsf{CA}_0$ ($\beta \ge 1$), iterated $\omega$-model reflection along computable well-orderings, and unique-solution $\forall X\exists!Y\,\theta(X,Y)$ axioms. The tower models $\mathcal{I}_F$ provide explicit non-invertible sentences $\chi \land \forall n\exists H\,\theta_F(n,H)$.
4. **Natural $\Pi^1_2$ Preimage of $\mathsf{ATR}_0$ (`thm:atr`)**: Over $\mathsf{ACA}_0$, $\mathsf{ATR}_0 \leftrightarrow \omega\mathsf{RFN}(\mathsf{ACA}_0 + \mathsf{I})$ where $\mathsf{I} \equiv \forall X[\mathsf{WO}(\varphi_X(0)) \to \mathsf{WOP}(\varphi_X)]$ is a natural $\Pi^1_2$-sentence built from the relativized Veblen functions (answering Hashimoto's question `#6.1`).

## Independent Computational & Formal Audit
- **Zero-Float Exact Verifier (`verify_omega_reflection_inversion.py`)**:
  - Audits all 5 clauses of `prop:wc` on ordinal/well-order comparison surrogates plus an explicit incomparable-pair countermodel confirming why `prop:wc(iv)` requires comparability whereas `prop:wc(v)` holds relative to a fixed genuine well-order $K_Y$.
  - Exhaustively checks provability logic $\mathsf{GL}$ derivability conditions (`prop:basic`), FGH dual equivalence `(eq:dual)`, and `lem:loeb` across finite transitive irreflexive Kripke frames ($|W|\le 4$) and all valuations.
  - Verifies finite tower soundness (`thm:B`), Cantorian diagonal escape `{j : j \notin (M)_j}` (`prop:HYP`), and $\mathcal{I}_F$ choice failure (`prop:IF`), plus exact Veblen term order axioms `(V1)-(V4)` on $\varphi_X(Y)$ up to bounded height.
- **Constructive Lean 4.36.0 (`OmegaReflectionInversion.lean`)**:
  - 20 constructive theorems covering initial-segment order comparison $\sigma \preccurlyeq \tau$ / $\sigma \prec \tau$, incomparable diamond counterexample separation, finite-tower uniform witness failure, Cantorian diagonal non-membership, FGH duality equivalences, Löb conservation rule, Veblen monotonicity/lifting, and choice-index bounds.
