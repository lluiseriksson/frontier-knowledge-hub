# Sweep #2870 — Complete Resolution of Question (5) (`arXiv:2612.04407`): Maximal Rank in Degree 3 for Generic Two-Forms in ALL Ranks $r \ge 6$ with $3 \mid r$

- **Date:** 2026-12-04
- **Paper:** BaiXun Deng, *Minimum finite covers killing the degree-three cohomology of elementary abelian groups*, `arXiv:2612.04407` (`math.GR`)
- **Contribution:** [#2795 — `contributions/2026-12-04_cohomology_h3_covers/NOTE.md`](../contributions/2026-12-04_cohomology_h3_covers/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-2893` | **Lemma ID:** `LEM-2026-12-04-333315626`
- **Verification:** Pure-stdlib zero-float Python verifier `OVERALL: ALL PASS` (`4910 ms`, SHA-256 `a7b96d7133f47fb9682f401bd75032b4c2c09755650708c306628762b85ffd62`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`, `5` axiom-free).

## Key Advances
1. **COMPLETE RESOLUTION of Question (5) (Section 11) & Fröberg–Lundqvist (2018) Question 5.2 in Degree 3:**
   - **Universal Unimodular $r = 6, t = 3$ Witness:** Explicit 3-term `{0,1}` two-forms in $\Lambda^2(\mathbb{Z}^6)$ with $18 \times 18$ minor $|\det| = 1$ (rows `{0,9}^c`), proving injectivity simultaneously over **every field of every characteristic**.
   - **Uniform Union Bound for ALL $r = 3k \ge 9$ and ALL $q \ge 3$:** Exact factorization $6E(\ell) = \ell((r-\ell)(2r-\ell-9)+2) \ge (r-1)(r-6)$ and $E(r)=r/3$ prove $\Pr(\mu \text{ not injective}) \le \frac{1}{2\cdot 3^{r/3}} + \frac{r-1}{3^{(r-1)(r-6)/6}} \le \frac{19}{162} < 1$ for every $r = 3k \ge 9$ and every $q \ge 3$ (covering all odd primes, char 0, and char 2 via $q=4$).
2. **Explicit Sparse `{0,1}` Full-Rank Witnesses at $r = 6, 9, 12, 15$** certified over $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_7$ (`216<=220` at $r=12$, `450<=455` at $r=15$), plus complete audit of Theorem E ($r=5$), Lemma `two:rows` (`23/64, 167/2048, 193/4096, 81/2048`), and Theorem D(ii) ($E_3$, order 243).
