# Frontier Radar — Sweep #989: Level-$p^2$ $\operatorname{sym}^2$ Moment, Constructive Hensel Lift & Zagier Local Bounds (`arXiv:2612.01772`)

- **Date:** 2026-12-03
- **Paper:** Zhiwei Liu, *Twisted moment of symmetric square $L$-functions of level $p^2$* ([arXiv:2612.01772](https://arxiv.org/abs/2612.01772), `math.NT`)
- **Contribution:** `#959` — [`contributions/2026-12-03_sym2_level_p2_zagier_local_audit/NOTE.md`](../contributions/2026-12-03_sym2_level_p2_zagier_local_audit/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-03-1012` | **Ledger ID:** `LEM-2026-12-03-14801`

## Key Verified Deliverables

1. **Constructive Hensel Lift & Exact Complete-the-Square Bijection (`Lemma 4.4`):** Proved exact $\mathbb{Z}$-identity $(2p^2c+n)^2 - (n^2-4p^2l^2) = 4p^2(p^2c^2+nc+l^2)$, constructive 1-step Newton lift $c' = c - u f(c)$ (`0 Classical.choice`), and exact $\mathfrak{S}_{p^{\alpha+1}} = -p$ iff $(\alpha=0 \land p\mid n)$ else $0$ (`532` bijections/Ramanujan sums, `120` $\mathfrak{S}_{p^{\alpha+1}}$, `24` 6-step lifts).
2. **NEW Uniform Strict Lower Bound on Zagier Local Euler Factors:** Simplified `Eq. (2.16)` to $1 + m(1-p^{-1}) + \chi p^{-1/2}$ over $\mathbb{Q}(\sqrt{p})$, proved finite polynomial truncation $\nu_{p^\gamma}(D)=0$ ($\gamma > \alpha+1$), and proved $(p-1)^2 > p$ for all $p\ge 3$, establishing the explicit universal bound $0 < P_D(p^{-1/2})^{-1} < 1$ for all $v_p(D) \ge 2$!
3. **Royer Coset Vanishing & Exponent Assembly:** Certified `100` Royer cosets (`Lemma 2.3`), `Remark 1.3` twist lengths $p^{9/8}, p^{3/2}$, Section 6 error domination $5/2 - 2\theta > 3/2$, Rouymi prefactor $\in (1/2, 1)$, and `Lemma 4.10` residue cancellation.
4. **Verification:** Python `ALL PASS` (`43 ms`, SHA-256 `5db6dd405864fa57ce502567751d037bc377cafd334fbf028bf9f964c97883a9`) + Lean 4.36.0 `20/20` (`2.29 s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `2` axiom-free `[]`).
