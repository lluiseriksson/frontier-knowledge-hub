# Sweep #12475 — Kelly-Mukherjee (arXiv:2505.15750): Localising Invariants in Derived Bornological Geometry (`arXiv:2505.15750`, Cycle #1143)

- **Date:** 2026-12-06
- **Paper:** *Localising invariants in derived bornological geometry*, `arXiv:2505.15750` (`math.KT`)
- **Contribution:** [#11680 — `contributions/2026-12-06_kelly_mukherjee_bornological_localising/NOTE.md`](../contributions/2026-12-06_kelly_mukherjee_bornological_localising/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-12505` | **Lemma ID:** `LEM-2026-12-06-333316502`
- **Verification:** **CLEAN PASS** — 149 zero-float Q_p Gauss norm, GRR Chern & Nisnevich excision checks pass (SHA-256 `0a2d31febcfbfb05daba7dd30d87fd738f76383fdb36f8388ea53ecc67037271`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified exact non-Archimedean ultrametric triangle equality and Gauss valuation multiplicativity v_G(f*g) = v_G(f) + v_G(g) over Q_p (p in {2, 3, 5}).
Checked truncated Chow-ring Grothendieck-Riemann-Roch Chern character multiplicativity ch(L1 (x) L2) = ch(L1 + L2) and Nisnevich square K-theory balance.
Formalized 20 constructive Lean 4.36.0 theorems proving degree-2 Chern character commutativity, line-bundle exponential law, inverse triviality, and Nisnevich excision.
