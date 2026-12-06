# Sweep #11439 — Model-Theoretic K_1 and Weak Morita Invariance for Modules Over Semisimple Rings (`arXiv:2511.05180`, Cycle #997)

- **Date:** 2026-12-06
- **Paper:** *Model-theoretic K_1 for modules over semisimple rings: (weak) Morita invariance*, `arXiv:2511.05180` (`Model Theory, Algebraic K-Theory & Semisimple Rings`)
- **Contribution:** [#10777 — `contributions/2026-12-06_banerjee_kuber_model_theoretic_k1_semisimple/NOTE.md`](../contributions/2026-12-06_banerjee_kuber_model_theoretic_k1_semisimple/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-06-11469` | **Lemma ID:** `LEM-2026-12-06-333316356`
- **Verification:** **CLEAN PASS** — OVH Python (`verify_banerjee_kuber_model_theoretic_k1_semisimple.py`, `-W error`, 34 checks) + Lean 4.36.0 (`BanerjeeKuberModelTheoreticK1Semisimple.lean`, 20 theorems, `-DwarningAsError=true`, 0 `omega`, 0 bad axioms) (SHA-256 `1e441c637c68261328eeb0c9b11f6af6187a845393e6a46ed100dc2a2dad9a3f`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- Weak Morita Invariance for Model-Theoretic K_1 (Theorem A & Corollary): computes K_1(M_{M_q(R)}) and corrects earlier infinite-vector-space formulas over finite fields.
- Semisimple Product Decomposition (Theorem B): proves K_1 commutes with finite products of infinite modules over Wedderburn-Artin semisimple rings.
