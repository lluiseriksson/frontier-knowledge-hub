# Finite-Sample Feature Recovery and Gradient-Aligned Activation Steering of Personas (`arXiv:2612.10211`)

- **Cycle:** `#2652` | **Contrib:** `#21887` | **Sweep:** `#24218`
- **Opportunity ID:** `OPP-2026-12-09-24123`
- **Domain:** `Artificial Intelligence, Activation Steering & Linear Features (cs.AI)`
- **Python Verifier (`-W error`):** [`verify_contrastive_persona_cosine_alignment.py`](./verify_contrastive_persona_cosine_alignment.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=69265e0f7cfb0ec5b4851b7f03da58b1ed2c778a2df16f8d494bc68bdb4613f0`
- **Lean 4.36.0 Module:** [`lean/ContrastivePersonaCosineAlignment.lean`](./lean/ContrastivePersonaCosineAlignment.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies contrastive shared-context cancellation x_i^+ - x_i^- = a_i*v_0 + zeta_i, Pythagorean decomposition ||mu_hat||^2 = U_n^2 + Q_n, and alignment cosine.

- Verified 3 exact-Q contrastive pairing cancellation, orthogonal projection <eps_perp, v_0> = 0, and alignment cosine pi_hat^2 in [0, 1] checks
- Formalized 20 Init-only Lean 4.36.0 theorems including shared_component_cancellation, orthogonal_dot_cancellation, and cosine_monotone_in_u_gap (ALL_ZERO_BAD)
