# VidPhysOracle: Benchmarking Video World Models Against Physically Grounded Futures (`arXiv:2612.11319`)

- **Cycle:** `#2180` | **Contrib:** `#18846` | **Sweep:** `#20632`
- **Opportunity ID:** `OPP-2026-12-08-20662`
- **Domain:** `Physical Video World Models & Verification Metrics (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_vidphys_oracle_fractions_skill.py`](./verify_vidphys_oracle_fractions_skill.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=cab77db2c62edbf50c9dadad357f46f198c12ddf04f01bd066bc873f3e6ddad6`
- **Lean 4.36.0 Module:** [`lean/VidphysOracleFractionsSkill.lean`](./lean/VidphysOracleFractionsSkill.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Fractions Skill Score unit interval bounds FSS in [0, 1], pointwise error inequality (p - g)^2 <= p^2 + g^2, and Jaccard IoU symmetry.

- Verified 3 exact-Q physical field FSS comparisons and Jaccard overlap bounds confirming FSS in [0, 1]
- Formalized 20 Init-only Lean 4.36.0 theorems including fssNum_eq_two_mul, fssErr_le_energy, and fssErr_mono_p (ALL_ZERO_BAD)
