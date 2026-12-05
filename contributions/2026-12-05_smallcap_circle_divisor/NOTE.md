# NOTE — arXiv:2611.41762: *Small cap decoupling, exponential sums and lattice points* (Xiangyu Wang, UIUC, Nov 2026)

## Breakthrough Frontier Results Verified
Applies Jeong–Oh small-cap decoupling on the moment curve in $\mathbb{R}^d$ (`d >= 4`) together with Bombieri–Iwaniec double large sieve to break records in BOTH exponential-sum exponent pairs and classical analytic number theory lattice-point counting:
1. **Gauss Circle & Dirichlet Divisor Record Exponent (`Thm. 1.3`):** Improves remainder exponent to
   $$\beta = \frac{293}{940} = 0.311702\dots$$
   beating Cen–Gao–Zhang–Zhang (`209/670` by `3/12596`), Huxley (`131/416` by `313/97760`), Li–Yang, and Voronoï (`1/3` by `61/2820`) for BOTH $|E(X)|$ and $|\Delta(X)|$.
2. **New Infinite Exponent-Pair Family Outside Known Convex Hull (`Cor. 1.2`, `Prop. 3.4`):**
   $$(k_d, \ell_d) = \left(\frac{2}{(d+2)(d^2+d+1)},\; 1 - \frac{3d^2+3d-1}{(d+1)(d+2)(d^2+d+1)}\right)$$
   strictly improves BOTH coordinates over Heath-Brown $(p_{d+1}, q_{d+1})$ for all $d \ge 4$ via $(d+2)(d^2+d+1)-d^2(d+3) = 3d+2 > 0$ and $2(d^3-2d^2-6d-1)>0$, alongside exceptional vertex pair $(k_*, \ell_*) = (89/2395, 4061/4790)$ rendering $V_6\dots V_9$ and $(p_m,q_m)_{m\ge 6}$ non-extreme.
3. **Full Linear-Program & Optimality Audit (`Tables 2, 3` & `Sec. 4.6`):** Recomputed all 11 close-pair (`tab:close`) and all 8 Watt-lemma (`tab:watt`) worst-case rational LP exponents identically in pure `Fraction` arithmetic, plus fractional binomials $\binom{1/2}{5}=7/256$, $\binom{1/2}{6}=-21/1024$ and Jacobian determinant $147/256 < 3/4$ showing $J_0 = P^4$ is optimal.

## Verified Files in This Contribution
- `verify_smallcap_circle_divisor.py` -> pure-stdlib zero-float rational verifier (`cert_smallcap_circle_divisor.json`)
- `SmallCapCircleDivisor.lean` -> 20 constructive zero-axiom Lean 4.36.0 theorems (`0 sorry`, `0 warnings`, `0 Classical.choice`, `0 Quot.sound`)
