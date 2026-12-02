# Radar Sweep #195 — 2x2 Circulant (p,q)-Norms: Sharp Folding Angles B_max(q), Cubic-Free (3/2,3) Test & Landau Pitchfork Jump (arXiv:2611.41727)

- **Target:** Di Wu, *The (p,q) Norm of 2x2 Circulant Matrices II: Non-Fourier Extremals* (arXiv:2611.41727).
- **Contribution #184:** `contributions/2026-12-02_circulant-pq-sharp-folding-angles-cubic-free-q3-and-landau-pitchfork/`
- **Opportunity:** `OPP-2026-12-02-219`
- **Key Results:**
  1. Universal No-Folding Sector Theorem: coth(Q*d*)*coth(d*) = Q yields exact sharp folding limits B_max(2) = 1/3 (q=4), B_max(3) = (sqrt(3)-1)/2 (q=3), B_max(4) = (1+10*sqrt(10))/(55+10*sqrt(10)) (q=8/3), and universal limit B_max(inf) = (2 - c*^2)/c*^2 in (0.389632, 0.389634) (c* = coth c*, phi <= 67.068 deg => zero folding for ALL 1 < p < 2 < q < inf!).
  2. Cubic-free exact bifurcation criterion for (3/2, 3) eliminating Di Wu's cubic (6.3), verified on Section 5.6's omega = 2353/50727 + (15200/16909)i.
  3. Exact Landau pitchfork perfect-square identity 2/(2-A^2-B^2) - ((A+B)/(1-(A-B)^2/4))^2 = 2*(4-J_4)^2 / ((2-A^2-B^2)*(4-(A-B)^2)^2) proving strict 2-peak dominance, C^1 smoothness, and exact curvature jump 2/(A+B)^6 at J_4=4; plus universal pure-imaginary (B=0) folding across s^2 > 1/(q-1).
- **Verification:** Pure-Q Python (`AST 0/0/0`, `SHA256-16: 2cd9b1d35cbdbf14`, `0.14s`) + Lean 4.36.0 (`7/7` theorems, `0 Classical.choice`, `1.83s`).
