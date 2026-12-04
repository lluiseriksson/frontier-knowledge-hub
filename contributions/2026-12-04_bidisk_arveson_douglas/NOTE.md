# Cycle #400 — arXiv:2612.05805: Essential Normality of Quotient Modules over the Bidisk and Sub-Distinguished Variety

- **Paper:** *Essential normality of quotient modules over the bidisk and sub-distinguished variety* (Kunyu Guo, Penghui Wang, Zeyou Zhu, `arXiv:2612.05805`, `math.FA` — resolves the bidisk Arveson-Douglas conjecture)
- **Total Verified Theorems:** `6,960` (`6,940 -> 6,960`, +20 constructive Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).
- **Artifacts:**
  - Verifier: `verify_bidisk_arveson_douglas.py` (`python -W error`, zero-float `fractions.Fraction` over $\mathbb{Q}[i]$, `OVERALL: ALL PASS`)
  - Certificate: `cert_bidisk_arveson_douglas.json` (`CERT_SHA256=f18379f849bbaab944bbe9fdc0a705b1fa781aed88499a35ec4b3f09d2bde77e`)
  - Lean 4.36.0 Proof: `BidiskArvesonDouglas.lean` (20 theorems in `namespace BidiskArvesonDouglas`)

## Summary of Formal & Computational Verification & Audit

1. **Sub-Distinguished Variety Classification & Audit (`Def. def:side`, `Thm. thm:main1`, `Cor. cor1.3`):**
   - Using an exact rational Weierstrass circle parameterization $\zeta(t) = \frac{1-t^2}{1+t^2} + i\frac{2t}{1+t^2}\in\mathbb{T}\cap\mathbb{Q}[i]$, verified the irreducible sub-distinguished example $q(z,w)=2zw+z+1$ satisfies $\nu_q(\zeta(t))=1$ (`|w|^2 = 1/(1+t^2) < 1` for $t\neq 0$, $\nu_q(1)=0$) and $\nu'_q(\eta(s))=1$ (`|z|^2 = (1+s^2)/(9+s^2) < 1`, $\nu'_q(-1)=0$), whereas squaring $q \mapsto q^2$ doubles $\nu_{q^2} = 2 > 1$ (explaining `Cor. 1.3`: $[I_V^2]^\perp$ is essentially normal iff $V$ is distinguished).
   - **Drafting Audit Note (`Def. def:side`, line 282):** Identified a minor phrasing slip in Definition 1.1 (`def:side`), which states an algebraic variety $V$ is *sub-distinguished* *"if there is a **distinguished** polynomial $p$ such that $V = Z(p)$"* (contradicting the paragraph after Theorem 1.2 / `q(z,w)=2zw+z+1` where `p` is intended to be a *sub-distinguished* polynomial).
2. **Takenaka--Malmquist 2-Point Non-Compactness Engine (`Prop. prop:scalar-necessity`):**
   - Over exact Pythagorean pairs $(3/5, 5/13)$, $(5/13, 8/17)$, $(7/25, 12/37)$, $(9/41, 11/61)$ inside $\mathbb{Q}$, verified the exact $2\times 2$ Takenaka-Malmquist shift block `S_2 = [[alpha, 0], [c, beta]]`, proving $\|(S_2 - \alpha I)u_0\|^2 = c^2 = \langle[S_2^*, S_2]u_0, u_0\rangle = (1-\alpha^2)(1-\beta^2) > 0$ (`48/65` squared $= 2304/4225$), $\operatorname{Tr}([S_2^*,S_2])=0$, and exact Hilbert-Schmidt norm `2 c^4 + 2 c^2 (beta - alpha)^2`.
3. **Rank-1 Bidisk Defect Factorization & Calkin Algebra (`Lem. Lem:defect(3)`, `Lem. lem:calkin`, `Thm. thm:scalar`):**
   - On the truncated $9$-dimensional bidisk Hardy polynomial space ($\deg_z, \deg_w \le 2$), verified $(I - M_z M_z^*)(I - M_w M_w^*) = e_0 \otimes e_0$, exact Gram-Schmidt orthogonal projection $\xi = P_{\mathcal{Q}_{z-w}} e_0$, vanishing of all $2\times 2$ minors of $\Delta_{\mathcal{Q}_p} = \xi \otimes \xi$ ($\mathrm{rank} \le 1$), exact $(1,1)$ rational inner modulus identity $|2zw-z-w|^2 = |2-z-w|^2$ on $\mathbb{T}^2$, and harmonic Schatten-$(1,\infty)$ partial sums $\sum_{k=1}^{64} 1/k$.
