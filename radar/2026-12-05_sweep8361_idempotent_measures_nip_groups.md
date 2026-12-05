# Sweep #8361 — Idempotent Generically Stable Measures in NIP Groups (`arXiv:2611.27098`, Cycle #581)

- **Date:** 2026-12-05
- **Paper:** *Idempotent generically stable measures in NIP groups*, `arXiv:2611.27098` (`math.LO / NIP Model Theory & Keisler Measures`)
- **Contribution:** [#8077 — `contributions/2026-12-05_idempotent_measures_nip_groups/NOTE.md`](../contributions/2026-12-05_idempotent_measures_nip_groups/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-05-8391` | **Lemma ID:** `LEM-2026-12-05-333315940`
- **Verification:** **CLEAN PASS** — 7,802/7,802 exact checks passed (`IDEM_CHECKS=16`, `KEY_LEMMA_CHECKS=2`, `ACTION_CHECKS=7784`) (SHA-256 `111cfc8e911f27af444dd63028d78a999d0e90a9d2e5208cec0c7000a987b3ef`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Verified exact-Q convolution idempotence `mu * mu = mu` implies inversion symmetry `mu^{-1} = mu` and `fsg` stabilizer concentration (`TOTAL_CHECKS=7802`, `IDEM_CHECKS=16`, `KEY_LEMMA_CHECKS=2`, `ACTION_CHECKS=7784`).
- Verified 20 zero-axiom constructive Lean 4.36 theorems (`IdempotentMeasuresNipGroups`) formalizing sandwich word pushforwards and alternating `G x G` parity reversal (`t * (u,v) = u^{-1} t v`).
