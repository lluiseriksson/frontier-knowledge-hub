# Cycle #385 — arXiv:2611.41451: Yang–Baxter Operator over the $p$-adic Numbers

- **Target:** `arXiv:2611.41451` (`math.QA`) — *Yang-Baxter Operator over the $p$-adic Numbers*
- **Contribution Directory:** `contributions/2026-12-04_padic_yang_baxter/`
- **Verifier:** `verify_padic_yang_baxter.py` (pure Python stdlib, **zero floats**, exact $\mathbb{Q}(X_1,X_2,X_3)$ rational functions, exact cyclotomic/polynomial quotient ring $\mathbb{Q}[x]/(x^8 - (p-1)x^4 + 1)$, exact integer-scaled `isqrt` interval bounds)
- **Formalization:** `PadicYangBaxter.lean` (`20` constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Verified Components

1. **Exact Rational Function Field $\mathbb{Q}(X_1,X_2)$ Identity Verification for $\Gamma_p$, $r(a)$, and Balanced Collapse:**
   - Verified the Gelfand–Graev $p$-adic local gamma reflection $\Gamma_p(a)\Gamma_p(1-a) \equiv 1$ (`eq:reflection`) identically in $\mathbb{Q}(X)$ for $p \in \{2,3,5,7,11\}$.
   - Verified the residue-disc weight involution $r(a) + r(2-a) \equiv 1 - p$ (`eq:r`) identically in $\mathbb{Q}(X)$.
   - Verified Lemma `lem:unbalanced` (`eq:C12`): under $a_1+a_2+a_3 = 1$ ($X_1 X_2 X_3 = p$), the non-factorizable coefficient $C_2 \equiv 0$ vanishes identically while $C_1 \equiv \Gamma_p(a_1)\Gamma_p(a_2)\Gamma_p(a_3)$ in $\mathbb{Q}(X_1,X_2)$.
2. **Ultrametric 4-Point Shell Integration & Bailey Involution (`prop:fourpoint`):**
   - Partitioned $\mathbb{Q}_p$ into exact ultrametric discs and shells for 4 distinct points $x_1, x_2, x_3, x_4 \in \mathbb{Q}_p$ with $|x_{12}|_p = |x_{34}|_p = 1$, $|x_{13}|_p = p^N$ ($N \in \{1,2,3\}$) and proved Eq. `eq:fourpointtrans` identically in $\mathbb{Q}(X_1,X_2,X_3)$ under $X_1 X_2 X_3 X_4 = p^2$.
   - Verified the Bailey involution $b=(1-a_2,1-a_1,1-a_4,1-a_3)$ preserves $a_1+a_2+a_3+a_4 = 2$ and squares to the identity.
3. **Coxeter Group ($S_4, S_6$), Yang–Baxter Word Reduction & Intertwiner Labels (`eq:ABCE`, `eq:unitarity`, `eq:Mint`, `eq:Dint`):**
   - Verified all braid and commutation relations in $S_4, S_6$, the 4-swap $R_{12} = s_2 s_1 s_3 s_2$, and the 12-transposition Yang–Baxter word $R_{12} R_{23} R_{12} = R_{23} R_{12} R_{23}$.
   - Verified symbolic representation label tracking $(\frac12+g_1,\frac12+g_2) \to (\frac{1+B}{2},\frac{1+C}{2}) \to (\frac{1-B}{2},\frac{1+C}{2}) \to (\frac{1-B}{2},\frac{1-C}{2}) \to (\frac12+g_2,\frac12+g_1)$ and exact unitarity cancellation $\mathcal R(\delta;g_1,g_2)\mathcal R(-\delta;g_2,g_1)=I$.
4. **Residue-Disc Averaging, Wu Relations `(W1)–(W4)`, and Exact Brute-Force Potts Jones Invariants (`sec:jones`, `app:wu`, `tab:values`):**
   - Represented $x = t_p^{1/4}$ algebraically with zero floating point in $\mathbb{Q}[x]/(x^8 - (p-1)x^4 + 1)$ (`q = p+1`, $\mathcal D = -(x^2+x^{-2})$, $\mathcal D^2 = p+1$, $\alpha = -x^{-3}$).
   - Exhaustively checked `(W1)–(W4)` across all spin tuples for $p \in \{2,3,5,7,11\}$.
   - Computed exact brute-force Potts state sums over all $(p+1)^N$ colorings for the unknot ($N=1$), right-handed trefoil $3_1$ ($N=2, w=3$), figure-eight knot $4_1$ ($N=3, w=0$), and cinquefoil $5_1$ ($N=2, w=5$), matching `V_{3_1}(t_p) = t_p + t_p^3 - t_p^4`, `V_{4_1}(t_p) = p^2 - 3p + 1` ($-1, 1, 11, 29, 89$ for $p=2,3,5,7,11$), and `V_{5_1}(t_p) = t_p^2 + t_p^4 - t_p^5 + t_p^6 - t_p^7`, together with integer-scaled `isqrt` Table 1 checks (`-138.2820`, `-950.1758`, `-8622.1019` for $3_1$).
5. **Continuous No-Go (`prop:nostr`) & Temperley–Lieb Crossing Limit (`app:crossing`):**
   - Verified the chordal loop integral $I(s) = \frac{p+r(-s)}{p+1} = \frac{p}{p+1}\frac{1-p^{-2-s}}{1-p^{-1-s}}$ gives $I(-2) = 0$ and $I(0) = 1$.
   - Verified exact reduced $2\times 2$ Temperley–Lieb / Kauffman braid matrices ($E_i^2 = 0$, $E_1 E_2 E_1 = E_1$, $b_i b_i^{-1} = I$) over $\mathbb{Q}[\zeta]/(\zeta^4+1)$ (`\zeta^2+\zeta^{-2}=0`).
