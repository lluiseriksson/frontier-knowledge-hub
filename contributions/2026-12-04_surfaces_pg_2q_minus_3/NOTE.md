# Cycle #403 — arXiv:2612.04806: Algebraic Surfaces of General Type with $p_g = 2q - 3$

- **Paper:** *Algebraic surfaces of general type with $p_g=2q-3$* (Jiabin Du, Songbo Ling, `arXiv:2612.04806`, `math.AG`)
- **Total Verified Theorems:** `7,020` (`7,000 -> 7,020`, +20 constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Artifacts:**
  - Verifier: `verify_surfaces_pg_2q_minus_3.py` (`python -W error`, zero-float symbolic Chow polynomial & `fractions.Fraction`, `OVERALL: ALL PASS`)
  - Certificate: `cert_surfaces_pg_2q_minus_3.json` (`CERT_SHA256=c64be3f3bd4fe98be0b856dab1998a7f5deda87632c9d8faea07f624d0af3500`)
  - Lean 4.36.0 Proof: `SurfacesPg2qMinus3.lean` (20 theorems in `namespace SurfacesPg2qMinus3`)

## Summary of Formal & Computational Verification & Audit

1. **Conormal Bundle Chern Class Polynomial & Grassmann Pushforward (`Prop. prop-conormal`):**
   - Verified symbolically in $\mathbb{Q}[H, K, e, c_2(U^\vee)]$ modulo degree $> 2$ that $c(Q) = c(U)^{-1}$ satisfies $c_1(Q)=H$, $c_2(Q)=H^2-c_2(U^\vee)$, $(a+b)c_1(Q)^2 - b c_2(Q) = a H^2 + b c_2(U^\vee)$, and $c(R) = ((1+H)c(\Omega_Z^1(H)))^{-1}$ expands to $c_1(R) = -K_Z - 3H$ and $c_2(R) = K_Z^2 + 4K_Z H + 6H^2 - c_2(T_Z)$, reproducing `eq-surface-conormal` identically across $n \in \{4,\dots,12\}$.
2. **Discriminant Twist Invariance & Final Miyaoka--Yau Contradiction (`Prop. prop-tangent`, `Thm. thm-main`):**
   - Verified rank-2 discriminant invariance $4c_2(F\otimes N)-c_1(F\otimes N)^2 = 4c_2(F)-c_1(F)^2$ and proved `eq-final-identity` symbolically inside $\mathbb{Q}[H,K,e]$:
     $$0 = \left(6+\frac{3b}{4}\right)\chi(\mathcal{O}_\Sigma) + \left(\frac{5b}{4}-2\right)(e(\Sigma)-3\chi(\mathcal{O}_\Sigma)) + \frac{6}{n}K_\Sigma\cdot H + \frac{3(n+6)}{n(n+1)}H^2,$$
     confirming $b - 2 = \frac{6(n-1)(n-4)}{n(n+1)} > 0$ for all $n \ge 6$ (`r = n+2 >= 8`).
3. **Exceptional Rank Eliminations & Complete Classification (`Prop. prop-rge8`, `Thm. thm-classification`):**
   - Verified Catalan Grassmannian degrees $\deg \mathrm{Gr}(2,6)=14 < 8\cdot 2$ and $\deg \mathrm{Gr}(2,7)=42 < 125$, `r=7` projective span mismatch ($\mathbb{P}^{12}$ vs $\mathbb{P}^{10}$), and exact $K_S^2 = 8(q-2) = 8\chi(\mathcal{O}_S)$, $e(S)=4(q-2)$ Noether invariants for $q \in \{6,\dots,12\}$.
   - Minor copy-editing typos noted in TeX: line 523 `"biratioanl"`, line 637 `"kernal of \beta"`.
