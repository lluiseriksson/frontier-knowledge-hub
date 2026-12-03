# Anti-Collusion Codes with Partial Traceability for Multimedia Fingerprinting: All-Zero-Axiom [] Lean 4 Descendant-Cone Monotonicity, Trace-All => IPP Hierarchy & 21-Pair Fano Complement Kernel

- **Original Paper:** Hongna Yang, Yujie Gu, Yiwei Zhang, Henk D. L. Hollmann & Grigory Kabatiansky, [arXiv:2612.03930](https://arxiv.org/abs/2612.03930)
- **Date (UTC):** 2026-12-03T05:43:59Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1f2c93428f2b4fd5`), Lean 4.36.0 `3/3` (**ALL 3 axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_anticollusion_partial_traceability.py`](src/verify_anticollusion_partial_traceability.py), [`lean/AnticollusionPartialTraceability.lean`](lean/AnticollusionPartialTraceability.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hongna Yang, Yujie Gu, Yiwei Zhang, Henk D. L. Hollmann, and Grigory Kabatiansky ([arXiv:2612.03930](https://arxiv.org/abs/2612.03930), *On Anti-Collusion Codes with Partial Traceability for Multimedia Fingerprinting*) bridge the traceability gap between trace-all separable codes (SCs) and trace-one identifiable parent property codes (MIPPCs) for multimedia fingerprinting collusion attacks.

## Our Verified Contribution

1. **ALL-ZERO-AXIOM `[]` Descendant-Cone Monotonicity, Trace-All => Trace-One Hierarchy & Complement-Fano 21-Pair Kernel Certification (Lean 4 `3/3`, ALL 3 axiom-free `[]`, `0 Classical.choice`):** Proves constructively with **ZERO axioms (`[]`)**: (a) universal parent inclusion `c in C -> c in desc(C)` and coalition monotonicity `C_1 <= C_2 -> desc(C_1) <= desc(C_2)` over arbitrary alphabets `Q` and lengths `n`; (b) universal traceability hierarchy: unique-coalition identification (trace-all) implies nonempty intersection over all generating coalitions (IPP / trace-one); and (c) exact kernel certification that the 7-word weight-4 complement Fano code produces `C(7, 2) = 21` pairwise distinct weight-2 AND-collusion fingerprints (exact 2-resilient AND-ACC!).
2. **AND-ACC, Staddon-Stinson-Wei Binary Majority Obstruction & Ternary `2-IPP` Audit (Python `0/0/0`):** Audits the 21/21 complement-Fano AND-fingerprints, certifies the binary majority-vote obstruction blocking binary `2-IPP` across all 35 Fano triples under full `[AND, OR]` marking cones, and verifies ternary `q = 3` `2-IPP` plus `basis3` `2-SC` vs `2-IPP` separation.
