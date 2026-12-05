# Cycle #470 — arXiv:2611.40595 (`Degree counting for singular SU(3) Toda systems`)

**Authors:** Youngae Lee, Haoyu Li, Juncheng Wei, Wen Yang, Lei Zhang
**Source:** [arXiv:2611.40595](https://arxiv.org/abs/2611.40595) (`Singular-V2.tex`)

## Key Findings & Independent Verification

1. **$A_2$ Pohozaev Ellipse, $S_3$ Weyl Orbit & Reflection Closure (`lem:fnd:local-unitary`, `lem:fnd:coarse-local`):**
   - Verified over $\mathbb{Q}(A, B)$ that the 6 permutations $P \in S_3$ of $\lambda_a = \frac{1}{3}(2A+B, -A+B, -A-2B)$ generate $\iota(x) = \lambda_a - P\lambda_a$ reproducing the exact 6 initial local masses $S_p^{(0)} = \{(0,0), (A,0), (0,B), (A,A+B), (A+B,B), (A+B,A+B)\}$ on $s^2 - st + t^2 = A s + B t$ (and the 5 regular nonzero pairs at $A=B=1$).
   - Verified that the Vieta involutions $R_1(s,t) = (A+t-s, t)$ and $R_2(s,t) = (s, B+s-t)$ preserve $s^2 - st + t^2 - As - Bt$ identically, obey $R_1^2 = R_2^2 = (R_1 R_2)^3 = \mathrm{Id}$, and satisfy Jensen's second-component cut $2y - x \le B$ at precisely $\{(0,0), (A,0), (A+B,B)\}$.
   - Confirmed Remark `rem:mass-sets-strict`: at $A=B=2$, setting $s=1$ yields $t^2 - 3t - 1 = 0$ with positive root $\tau = (3+\sqrt{13})/2 \in (3, 4)$ ($3^2 < 13 < 4^2 \implies 3 < \tau < 7/2 < 4$), giving $4\pi\tau \in \mathcal{C}_i(\alpha)\setminus\Gamma_i(\alpha)$.
2. **Exact Bivariate Generating Polynomials & Chen–Lin Reduction (`eq:F`, `eq:P`, `eq:Q`, `cor:thm:integer-degree`):**
   - Verified exact bivariate identity $P_{a+1, b+1}(x, y) \equiv (1-x)(1-y)(1-xy)\, Q_{a,b}(x,y)$ across all $36$ integer pairs $(a,b) \in \{0,\dots,5\}^2$, proved $Q_{a,b}(1,1) = \frac{1}{2}(a+1)(b+1)(a+b+2)$, confirmed strictly positive coefficients $d_{k,l} \ge 1$ whenever $\chi \le 0$ and $\alpha_{p,i} \in \mathbb{Z}_{\ge 0}$, and verified edge reduction $d_{k,0} = d_k^{\mathrm{sc}} = \frac{1}{k!}\prod_{j=1}^k(j-\chi)$ for $\chi \in \{2, 0, -2, -4\}$.
3. **Torus Degree Sign Flip to $-2$ Under Positive Noninteger Sources (`thm:main`, `Abstract`):**
   - Evaluated the fractional-exponent jump series $\mathscr{J}_\alpha(x,y) = F(x,y)^{\chi-\ell}\prod_{p\in S} P_{A_p,B_p}(x,y)$ directly in exact rational arithmetic on a torus ($\chi = 0, \ell = 1$): confirmed regular degree $d^{\mathrm{reg}} = 1$ across all positive rectangles, constant asymptotic integer degree $Q_{a,b}(1,1)$ vs unbounded oscillation for fractional $(A,B)$, and exact degree $-2$ at $(A,B,r,s) \in \{(5/4,5/4,7/3,7/3), (7/4,7/4,3,3), (11/4,11/4,6,6)\}$.
