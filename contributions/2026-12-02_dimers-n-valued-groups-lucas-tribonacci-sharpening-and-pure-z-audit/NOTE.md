# Exact Zero-Cancellation Lucas–Tribonacci Sharpening & Pure-$\mathbb{Z}$ Audit of Dimers and $n$-Valued Groups

- **Original Paper:** Mikhail Kornev (Steklov Mathematical Institute / HSE University), *"Dimers and $n$-Valued Groups"*, [arXiv:2612.02364](https://arxiv.org/abs/2612.02364) (2026).
- **Author Attribution Policy:** The elementary $n$-valued group polynomials $p_n(x, y, z) = P_n(e_1, e_2, e_3)$, the dimer-model Kasteleyn spin interpretation, Bardakov–Kozlovskaya Conjecture 3.3(2) resolution (`thm:symmetric-sign-support`), log-concavity (`thm:original-coefficients`, `prop:logarithmic-arcs`), first-coefficient dominance (`thm:max-first`), and analytic estimates (Theorem 8.1, Proposition 8.2) belong to Mikhail Kornev (arXiv:2612.02364). Our contribution provides an exponential sharpening of Proposition 8.2 via an exact Lucas–Tribonacci identity and a complete zero-float / Lean 4.36.0 certification.

## Summary of New Results

1. **Exact Zero-Cancellation Lucas–Tribonacci Theorem & Exponential Sharpening of Proposition 8.2:**
   Using Waring sign-uniformity (every monomial $e_1^i e_2^j e_3^k$ in the power sum $\pi_r$ carries sign $(-1)^j$, independent of $i, k, r$), we prove that Newton's recurrence $\pi_r = e_1 \pi_{r-1} - e_2 \pi_{r-2} + e_3 \pi_{r-3}$ has **zero cancellation** in elementary symmetric coordinates. Consequently, $\|\pi_r\|_{1,e}$ equals **exactly** the Lucas–Tribonacci sequence $L_r^{(3)} = 1, 3, 7, 11, 21, 39, 71, \dots$ satisfying $L_r^{(3)} = L_{r-1}^{(3)} + L_{r-2}^{(3)} + L_{r-3}^{(3)}$, and we prove universally for **all** $r \ge 1$ in Lean 4:
   $$20^r L_r^{(3)} \le 2 \cdot 37^r \quad \Longleftrightarrow \quad \|\pi_r\|_{1,e} \le 2 \cdot \left(\frac{37}{20}\right)^r \quad (\text{asymptotic base } \tau_3 \approx 1.8393 < 2),$$
   exponentially sharpening Proposition 8.2's $2^{n+1} Z_n$ envelope to $O((37/20)^n)\, Z_n$.

2. **From-Scratch Pure-$\mathbb{Z}$ Newton–Girard Construction & Audit ($n = 2, \dots, 8$):**
   Constructs $p_n(x, y, z)$ and $P_n(e_1, e_2, e_3)$ over $\mathbb{Z}$ using exact root-of-unity power sums $S_m(x, y) = n \sum_{r=0}^m \binom{nm}{nr} x^r y^{m-r}$ and independently certifies Kornev's full-support, balanced-maximum, Bardakov–Kozlovskaya vanishing, toroidal Kasteleyn spin sign $(-1)^{jk+(n+1)j+k}$, strict log-concavity, and strict first-coefficient dominance theorems.

3. **Pure-$\mathbb{Q}$ & Zero-Axiom Lean 4 Audit of Theorem 8.1 Analytic Bounds:**
   Independently certifies $1/4 + 1/16 + 1/128 = 41/128$, exact rational evaluation $G_{\mathrm{ub}} = 21/116 < 1/5$, $(3/2) e^{1/5} < 2$, and $129/320 < 842/1215 < \ln 2$.

## Verification Artifacts

- **Pure-$\mathbb{Z}/\mathbb{Q}$ Verifier:** `verify_dimers_nvalued_groups.py` (`python -W error`, `AST_AUDIT: 0/0/0`, `SHA256-16: 34206233aea332d0`, `OVERALL: ALL PASS`).
- **Lean 4.36.0 Formalization:** `DimersNValuedGroups.lean` (`lean -DwarningAsError=true`, `5/5` theorems, `0 sorry`, `0 Classical.choice`, `2` ZERO-AXIOM theorems).
