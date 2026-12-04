# Cycle #370: Rubin's Conjecture at the Prime $2$ (`arXiv:2612.05177`)

- **arXiv ID:** `2612.05177` (`math.NT`)
- **Authors:** Ashay Burungale, Yukako Kezuka
- **Contribution ID:** `contributions/2026-12-04_rubin_conjecture_p2`
- **Target Theorem Milestone:** `6,360 / 6,360` cumulative machine-checked Lean 4.36.0 theorems

## Summary of Audited Claims & Exact Verifications

1. **Local Lubin–Tate Tower & $2$-Adic Logarithm Splitting (`lem:split`, `lem:cond`, `lem:levels`, `lem:locglob`):**
   - Verified $(\mathcal O/2^m\mathcal O)^\times$ orders $3\cdot 2^{2m-2}$ ($m=1\dots 4$), $|\mu_6| = |(\mathcal O/3\mathcal O)^\times| = 6$, ring-class degrees $[K'[2^m]:K']=3\cdot 2^{m-1}$, and truncated $2$-adic logarithm Frobenius eigenspaces verifying $\operatorname{ord}_2(\log\sqrt{-3}) = 1$ in $G^+$ and $(1+2^m\mathcal O) \mapsto 2^{m-2}G^-$.

2. **CM Elliptic Curve $27\text{a}1$ & Explicit Elliptic Unit at $\eta = 1 + 3\zeta_3$ (`lem:curve`, `lem:eta`, `lem:distrib`, `prop:exact`):**
   - Verified $\#E(\mathbb F_2) = 3$ ($a_2 = 0$), $\#E(\mathbb F_4) = 9 = 3^2$, and $3$-torsion point $P_0 = (3,4)$ on $y^2 + y = x^3 - 7$.
   - Over the exact coordinate quotient ring $\mathbb Q(\zeta_3)[x,y]/(g(x), (y+\tfrac{1}{2})^2 - x^3 + \tfrac{27}{4})$ ($g(x) = x^3 + \tfrac{81\zeta_3+54}{7}$), computed $[3]P$ symbolically and proved **$[3]P = (\zeta_3^2 x(P), -y(P) - 1)$** identically (`lem:eta`), plus the distribution factor $\beta^{-3}$ on $E[2]\setminus\{O\}$ and Coates–Wiles derivative $\delta(\xi_\eta) = -(7-\eta) = -3\zeta_3^2\eta$ of odd norm $63$.

3. **Explicit Heegner Point $Y$ over $\mathbb Q(\sqrt{-11})$ & Herbrand / BSD Rank Bound (`thm:index`, `lem:herbrand`, `cor:ranks`):**
   - Verified $Y = \bigl(\tfrac{1-\sqrt{-11}}{2}, -1-\sqrt{-11}\bigr) \in E(\mathbb Q(\sqrt{-11}))$ and computed exact $[3]Y = \bigl(\tfrac{37}{36}, -\tfrac{1}{2}+\tfrac{155}{216}\sqrt{-11}\bigr)$, confirming $t([3]Y) = \tfrac{222}{108-155\sqrt{-11}}$ with odd denominator norm $275939$ ($\operatorname{ord}_2 = 1$).
   - Computed $a_1 \dots a_{60}$ of $f = q\prod(1-q^{3m})^2(1-q^{9m})^2$, checked $h(A_n^-)=2^n$ (`n=2..10`), and checked $\sum_{1\le k\le n, k\text{ odd}} 2^k = \tfrac{2}{3}(4^{\lceil n/2\rceil}-1)$ (`n=0..15`).

## Artifacts & Checks
- Python verifier: [verify_rubin_conjecture_p2.py](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_rubin_conjecture_p2/verify_rubin_conjecture_p2.py) (`python -W error`, pure stdlib exact $\mathbb{Q}(\zeta_3), \mathbb{Q}(\sqrt{-11})$ + quotient rings, zero floats)
- JSON certificate: [cert_rubin_conjecture_p2.json](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_rubin_conjecture_p2/cert_rubin_conjecture_p2.json)
- Lean 4.36.0 proof: [RubinConjectureP2.lean](file:///C:/Users/lluis/.gemini/antigravity/scratch/msi-scout-qa/frontier-knowledge-hub-msi2/contributions/2026-12-04_rubin_conjecture_p2/RubinConjectureP2.lean) (`20` theorems, `lean -DwarningAsError=true`, zero `sorry`, zero warnings, zero `Classical.choice`)
