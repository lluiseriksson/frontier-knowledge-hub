# Cycle #409: arXiv:2612.06097 — Separable Counterexample to Cadney–Linden–Winter & Conditioned Zhang–Yeung Violation

- **Paper:** *Quantum entropies violate classical entropy inequalities without entanglement* ([arXiv:2612.06097](https://arxiv.org/abs/2612.06097), Marco Fanizza)
- **Category:** `cs.IT`
- **Target Score:** `7,140 / 7,140` cumulative constructive Lean 4.36.0 theorems

## 1. Exact Mathematical Claims Audited & Verified
1. **Zhang–Yeung Expansion & 5-Party Balance (`Eq. (eq:coefficients)`):**
   Expanding $\mathcal{Z} = 2I(A:B|C) + I(A:C|B) + I(B:C|A) + I(A:B|D) + I(C:D) - I(A:B)$ gives the exact nonzero subset weights $\{A:-2, B:-2, C:-1, AB:3, AC:3, BC:3, AD:1, BD:1, CD:-1, ABC:-4, ABD:-1\}$. Verified $\sum_I c_I = 0$ and $\sum_{I \ni p} c_I = 0$ for all $p \in \{A, B, C, D\}$, so conditioning on quantum memory $Q$ cancels $S(Q)$ identically ($\mathcal{Z}_Q = \sum_I c_I S(X_I Q)$) and remains balanced across all 5 parties.
2. **Six-Product-State Construction & Classical $\varepsilon=0$ Limit (`Eq. (eq:six-branches)`):**
   - Verified weight normalization ($2/7 + 5 \cdot 1/7 = 1$) and trace-distance convergence slope $\frac{1}{2}\|\rho_\varepsilon - \rho_0\|_1 \le \frac{8}{7}|\varepsilon|$.
   - Verified conditional independence at $\varepsilon = 0$: given $B = 1$ (weight $6/7$), $A \perp C \mid B$ and $D \perp C \mid B$ with $\Pr(A=0|B=1,C=c) = \Pr(D=0|B=1,C=c) = 2/3$, forcing $\mathcal{Z}_Q(\rho_0) = 0$.
3. **Exact Perturbative Variance Table & Negative Asymptotic Coefficient (`21 \sum c_I a_I = -1`):**
   - Computed exact rational group variances $a_I = \sum_{G \not\ni 0010} \sum_{x \in G} p_x (t_x - \bar{t}_G)^2$ over all 15 nonempty subsets of $\{A, B, C, D\}$, reproducing all 11 entries of Fanizza's table ($21 a_I = \{A:6, B:34, C:2, AB:33, AC:0, BC:26, AD:0, BD:18, CD:0, ABC:24, ABD:18\}$) and observing $21 a_{BCD} = 6$ (irrelevant to the sum since $c_{BCD} = 0$).
   - Confirmed exact total: $21 \sum_I c_I a_I = -12 - 68 - 2 + 99 + 78 + 18 - 96 - 18 = -1 < 0$, establishing $\mathcal{Z}_Q(\rho_\varepsilon) = \frac{1}{21} \varepsilon^2 \ln \varepsilon^2 + O(\varepsilon^2) < 0$ for small $\varepsilon \ne 0$, strictly separating $\mathcal{C}_5 \subsetneq \mathcal{S}_5$.
4. **Exact $2 \times 2$ Qubit Block Determinant Scaling:**
   Verified over `Fraction` at $\varepsilon \in \{1/10, 1/20, 1/50\}$ that every non-anchor block satisfies $\operatorname{Tr}(M^I_z(\varepsilon)) = P_G$ and $\det M^I_z(\varepsilon) / (P_G a_G \varepsilon^2) \to 1$ with relative residual bounded well within $O(\varepsilon^2)$.

## 2. Verification Artifacts
- [verify_separable_zhang_yeung_violation.py](verify_separable_zhang_yeung_violation.py): pure-stdlib zero-float rational verifier (`OVERALL: ALL PASS`, `CERT_SHA256 = f24b32be56163d0333b8b9acb3cdfad24e6f38c318b6d7ff34ebb29e673ed13f`).
- [SeparableZhangYeungViolation.lean](SeparableZhangYeungViolation.lean): 20 constructive zero-dependency Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`).
- [cert_separable_zhang_yeung_violation.json](cert_separable_zhang_yeung_violation.json): canonical JSON certificate.
