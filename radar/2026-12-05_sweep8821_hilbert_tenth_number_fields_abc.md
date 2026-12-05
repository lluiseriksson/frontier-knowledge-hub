# Sweep #8821 — Hilbert's Tenth Problem for Number Fields Under abc (V_K) (`arXiv:2611.24748`, Cycle #593)

- **Date:** 2026-12-05
- **Paper:** *On Hilbert's tenth problem for number fields*, `arXiv:2611.24748` (`Diophantine Geometry, Computability & Number Theory`)
- **Contribution:** [#8514 — `contributions/2026-12-05_hilbert_tenth_number_fields_abc/NOTE.md`](../contributions/2026-12-05_hilbert_tenth_number_fields_abc/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8851` | **Lemma ID:** `LEM-2026-12-05-333315952`
- **Verification:** **CLEAN PASS** — ZERO-FLOAT VERIFICATION: 351 exact checks PASS (`PHEIDAS_ODD_VAL_CHECKS=217`, `NORTHCOTT_DEG_CHECKS=134`); Lean 4.36.0 `HilbertTenthNumberFieldsAbc.lean` PASS (`THM_COUNT=20`, `BAD_AXIOMS=0`, `-DwarningAsError=true`) on `ovh-compute`. (SHA-256 `55ee2b1a96446e133309022b2942ccd938baa594a8576b07f04f91e73a55bea5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
**Conditional HTP Negative Solution (`Theorem 1.1`, `Corollary 1.2`):** Over any number field $K$ satisfying Vojta's $V_K$ ($abc$ conjecture) and admitting $E/\mathbb{Q}$ with $0 < \operatorname{rk} E(\mathbb{Q}) = \operatorname{rk} E(K)$ (satisfied unconditionally for every quadratic field via Zywina 2025), $\mathbb{Z}$ is Diophantine in $K$.
**Quantitative Margin $d \ge 7$ (`Lemma 2.2`, `Lemma 6.1`):** Using $2 \le n + (n \bmod 2)$, Vojta $V_K$ delivers $(d - 4 - 2\varepsilon) h(b) \le N'(G(b))$, while odd-valuation Pheidas constraints $(\lambda/g - 1)^2/g, (\beta - b)^2/\lambda \in \Phi$ force $N'(G(b)) \le 2h(b) + O(1)$, bounding $h(b)$ when $d \ge 7$.
**Exact Symbolic + Computational Verification:** Formalized 20 zero-axiom Lean 4 theorems alongside 351 Python checks (`PHEIDAS_ODD_VAL_CHECKS=217`, `NORTHCOTT_DEG_CHECKS=134`) covering the $d \ge 7$ necessity bound and Pheidas valuation forcing.
