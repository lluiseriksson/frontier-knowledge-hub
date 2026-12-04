# AuditMap: Self-Auditing Spatial Video Agents with Persistent Map: Constructive Lean 4 Universal Persistent-Map Coverage Transitivity proving monotonic verified landmark counts `m0 <= m1` and `m1 <= m2` imply `m0 <= m2` with non-negative cumulative gain `(m1 - m0) + (m2 - m1) = m2 - m0`

- **Original Paper:** Weixing Wang, Joya Chen, Zifeng Ding, Christoph Meinel, Kevin Qinghong Lin, [arXiv:2612.00260](https://arxiv.org/abs/2612.00260)
- **Date (UTC):** 2026-12-04T12:06:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2178f9129df1c28c`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_auditmap_spatial.py`](src/verify_auditmap_spatial.py), [`lean/AuditmapSpatial.lean`](lean/AuditmapSpatial.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weixing Wang, Joya Chen, Zifeng Ding, Christoph Meinel, Kevin Qinghong Lin ([arXiv:2612.00260](https://arxiv.org/abs/2612.00260), *AuditMap: Self-Auditing Spatial Video Agents with Persistent Map*) study AuditMap: Self-Auditing Spatial Video Agents with Persistent Map.

## Our Verified Contribution

1. **Universal Persistent-Map Coverage Transitivity proving monotonic verified landmark counts `m0 <= m1` and `m1 <= m2` imply `m0 <= m2` with non-negative cumulative gain `(m1 - m0) + (m2 - m1) = m2 - m0` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AuditMap Persistent Spatial Map Monotonicity Bound) (Python `0/0/0`, `2178f9129df1c28c`):** exact-Q/integer verification.
