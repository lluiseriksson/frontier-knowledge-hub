# Radar Sweep #199 — Schatten Ball Intersection & Difference: Closed-Form 1-Cut/2-Cut Rate Functions with 3rd-Order GWW Transitions, Global Duality & Curvature Reciprocity (arXiv:2611.41258)

- **Target:** Siyu Wang & Qiang Zeng, *Volume asymptotics of Schatten ball intersection and difference* (arXiv:2611.41258).
- **Contribution #186:** `contributions/2026-12-02_schatten-ball-closed-form-2cut-gww-transitions-global-duality-and-curvature-reciprocity/`
- **Opportunity:** `OPP-2026-12-02-223`
- **Key Results:**
  1. Complete closed-form 1-cut & 2-cut solution of the open variational problem `(1.11)` for `(p,q) = (inf, 2)`: `Phi_{inf,2}(r) = (1/2)*(2r^2-1)^2` on `[1/2, 3/4]` and `1/8 + (1/4)*log(1/(4*(1-r^2)))` on `[3/4, 1)` (inner edge `a = sqrt(4r^2-3)`), with exact C^2 third-order GWW transition at `r_c = sqrt(3)/2` (`Delta f''' = 32`).
  2. Complete closed-form 1-cut & 2-cut solution of `(1.11)` for `(p,q) = (4, 2)`: `Phi_{4,2}(r) = (1/8)*log((2+3*beta)/3) + (3*beta-1)*(beta-1)/16` (`r^4 = (1+beta)^2/(2+3*beta)`) on `[16/27, 4/5]` and `(1/8)*log(1/(3*(1-r^4)))` on `[4/5, 1)` (shifted Wigner semicircle pushforward), with exact C^2 third-order transition at `r_c = (4/5)^(1/4)` (`Delta f''' = 15625/512 = 5^6/2^9`).
  3. Exact global intersection duality `I_{p,q}(r) - I_{q,p}(1/r) == (1/2)*log(b_p/(r*b_q)) + (1/4)*(1/q - 1/p)`, universal derivative law `dI/d(log r) = ((p+q)/(2*(p-q)))*(x-1)*(x+(p-q)/(p+q))`, exact 2nd-order jump `2*p*q^2/(p-q)^2` at `s_{p,q}`, critical curvature `2*p^2*q/(p-q)^2` at `r_{p,q}^-` with exact `(p <-> q)` reciprocity, left-right Gaussian curvature matching (`C_{4,2} = 8`, `C_{inf,2} = 2`), and explicit quadratic closure of `(1.8)` for all `p = 2q`.
- **Verification:** Pure-Q Python (`AST 0/0/0`, `SHA256-16: 522652ef247f91a7`, `0.17s`) + Lean 4.36.0 (`7/7` theorems, `0 Classical.choice`, `2.31s`).
