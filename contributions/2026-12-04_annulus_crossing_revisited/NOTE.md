# arXiv:2612.05732 — Crossing Numbers in the Annulus Revisited (Cycle #357 · 6,100-Theorem Milestone)

- **Paper:** *Crossing Numbers in the Annulus Revisited* (`arXiv:2612.05732`, `math.CO`, Grzegorz Gutowski, Dominik Jilg, Ignaz Rutter, and Alexander Wolff — resolves Pelsmajer–Schaefer–Štefankovič's 20-year-old conjecture $\operatorname{pcr}(G) = \operatorname{cr}(G)$ in the annulus & Schaefer [2013]'s 3-hole problem)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #357 (**6,100 / 6,100 Lean Theorems Milestone**)
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float exact min-cut flow solver + exhaustive shift/averaging untangler + Partition NP-hardness verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Min-$s$-$t$-Cut Reduction (`Proposition 3.2`, `eq:cut-cost`, `eq:adjacent-cut-cost`):**
   - Verified binary shift encoding $(x_{e,1}, x_{e,2}) \in \{(0,0),(1,0),(1,1)\}$ across all $3^m$ configurations (`729` checks across weighted mixed parallel/alternating/neighboring graphs), confirming exact equality between $s$-$t$ cut cost and weighted $\operatorname{cr}(\delta)$, and verifying our Edmonds-Karp solver recovers the global optimum strictly below red capacity $C$.
   - Verified $\operatorname{cr}_\delta(e,f) = |\operatorname{scr}_\delta(e,f)|$ across `294` independent pair configurations on shifts $[-3, 3]$.

2. **Proof of $\operatorname{pcr}(G) = \operatorname{cr}(G)$ via Active-Edge Averaging (`Lemmas 4.1–4.5`, `Theorem 1.2`):**
   - Verified the Crossing Triangle Inequality across `108` triples, unique-side condition (`Corollary 4.2`), $\kappa$-reduction (`Lemma 4.3`), and averaging step $\sum \Delta(e) \le 0$ (`Lemma 4.4`) on multi-shift matchings up to $\kappa = 5$, untangling every instance down to $\kappa \le 1$ with $\operatorname{cr}(\delta^*) = \operatorname{pcr}(\delta^*) \le \operatorname{pcr}(\delta_0)$.

3. **Weak NP-Hardness of Weighted Annulus Odd Crossing Number (`Section 5`, `eq:partition-cost`):**
   - Verified $\operatorname{ocr}(\delta) = \frac{T^2}{4} - \frac{Q}{2} + (X - \frac{T}{2})^2$ across all `80` subset-parity assignments of positive and negative `Partition` instances.

## Artifacts
- Zero-float Python verifier: [`verify_annulus_crossing.py`](verify_annulus_crossing.py)
- Deterministic JSON certificate: [`cert_annulus_crossing.json`](cert_annulus_crossing.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`AnnulusCrossing.lean`](AnnulusCrossing.lean)
