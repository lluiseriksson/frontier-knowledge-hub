# Commuting Skew Products and Twisted Rational Maps (`arXiv:2612.06103`)

- **Authors:** Hongming Nie, Shengyuan Zhao
- **Cycle:** #440 (`2026-12-05`)
- **Domain:** `math.DS` / `math.AG` (`7,760` cumulative Lean 4.36.0 theorems)
- **OV=0 Check:** Verified `2612.06103` absent from `radar`, `contributions`, `ledger`, `dispatch/agent_opportunities.json` prior to formalization.

## Exact Symbolic Polynomial & Rational Verification (`verify_commuting_skew_products.py`)

Executed cleanly under `python -W error` using exact multivariate polynomial rings $\mathbb{Q}[x, z]$, $\mathbb{Q}[U^{\pm 1}, A]$, and rational functions $\mathbb{Q}(z)$, $\mathbb{Q}(x, z)$ (zero floats anywhere):
`CERT_SHA256=13c0321ca90d2d01055442b73f75246c800898cb4b0e28461d4ab7f7bc39015f` (`OVERALL: ALL PASS`).

1. **Split & Non-Split Monomial Commuting Skew Products (`Sec. 2.1–2.2`):**
   - Verified symbolic equality $\Phi \circ \Psi = \Psi \circ \Phi = (x^6, x^{-1} z^6)$ for $(x^2, z^2/x)$ and $(x^3, x z^3)$.
   - For the Pell / Chebyshev $T_4, T_5$ non-split pair (`Eqs. 452–466`), verified symbolically in $\mathbb{Q}[x]$ that $a(p(x)) = \lambda(x)^2 a(x)$, $a(q(x)) = \mu(x)^2 a(x)$, degree-19 cocycle $(\lambda \circ q)\mu = (\mu \circ p)\lambda$, base commutativity $p \circ q = q \circ p$, and exact rational commutation $\Phi(\Psi(x, z)) = \Psi(\Phi(x, z))$ across 30 rational lattice points.
2. **Dickson–Tchebyshev Recurrence & Commuting Pair (`Rem. 307, Sec. 2.3`):**
   - Verified $\mathfrak{D}_n(U + A/U, A) = U^n + (A/U)^n$ identically in $\mathbb{Z}[U^{\pm 1}, A]$ for $n = 1..6$, symbolic identity $\mathfrak{D}_2(\mathfrak{D}_3(X, A), A^3) = \mathfrak{D}_3(\mathfrak{D}_2(X, A), A^2) = \mathfrak{D}_6(X, A)$, and full symbolic degree-20 commutation of $(x^4, x z^2 - 2 x^2)$ with $(x^5, x z^3 - 3 x^2 z)$.
3. **Isotrivial & Non-Isotrivial Lattès Families (`Sec. 2.4–2.5`):**
   - Verified symbolic degree-36 univariate commutation $L_2(L_3(z)) = L_3(L_2(z))$ identically in $\mathbb{Q}(z)$, plus non-split twisted commutation $f_x \circ g_x = g_x \circ f_x$ over $\mathbb{Q}(x, z)$.
   - Verified Legendre elliptic curve $V^2 = U(U-1)(U-x)$ tangent-chord duplication morphism numerator $(u^2 - x)^2$, harmonic $j(2) = 1728 \neq j(3) = 21952/9$, establishing non-isotriviality.

## Constructive Zero-Axiom Lean 4.36.0 Proof (`CommutingSkewProducts.lean`)

- `20` public `theorem`s verified under `lean -DwarningAsError=true` with `0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`.
- Includes universal Pell identity `chebyshev_t2_pell` ($(2x^2 - 1)^2 - 1 = (x^2 - 1)(2x)^2$), Dickson $D_2/D_3$ evaluation witnesses, Theorem A/B cocycle symmetries, Galois cover bound $\le 12$, Lattès degree-36 arithmetic, and Legendre $j$-invariant witnesses.
