# Query Budget and Feedback Reliability in Active Test-Time Adaptation Under Natural Domain Shift: Constructive Lean 4 Universal feedback-reliability equivalence proving that out of `Q` active human queries (`n <= Q` corrupted), effective clean supervision `Q - n` equals the full budget `Q` IFF human feedback noise vanishes (`n = 0`)

- **Original Paper:** Samuel Babalola, Akachi David Nwanze, Anjeline Noel Odero, Oche David Ankeli, Marvin Ogore, [arXiv:2612.03514](https://arxiv.org/abs/2612.03514)
- **Date (UTC):** 2026-12-04T04:51:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1061d7bf04c09084`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bitta_cassava_qb.py`](src/verify_bitta_cassava_qb.py), [`lean/BittaCassavaQb.lean`](lean/BittaCassavaQb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Samuel Babalola, Akachi David Nwanze, Anjeline Noel Odero, Oche David Ankeli, Marvin Ogore ([arXiv:2612.03514](https://arxiv.org/abs/2612.03514), *Query Budget and Feedback Reliability in Active Test-Time Adaptation Under Natural Domain Shift*) study Query Budget and Feedback Reliability in Active Test-Time Adaptation Under Natural Domain Shift.

## Our Verified Contribution

1. **Universal feedback-reliability equivalence proving that out of `Q` active human queries (`n <= Q` corrupted), effective clean supervision `Q - n` equals the full budget `Q` IFF human feedback noise vanishes (`n = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Active Test-Time Adaptation Binary-Feedback Reliability Budget Partition) (Python `0/0/0`, `1061d7bf04c09084`):** exact-Q/integer verification.
