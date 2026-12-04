# GCP: A Safety-Aware, Payment-Agnostic Commerce Protocol for Automotive and Mobility Agents: Constructive Lean 4 Universal commerce-escrow balance proving any mobility-agent transaction capped at authorized escrow (`spent <= cap`) settles with exact refund `cap - spent` conserving `spent + (cap - spent) = cap`

- **Original Paper:** Jipu Su, [arXiv:2612.01127](https://arxiv.org/abs/2612.01127)
- **Date (UTC):** 2026-12-04T09:45:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dbbe6865f1511f73`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gcp_mobility_tx.py`](src/verify_gcp_mobility_tx.py), [`lean/GcpMobilityTx.lean`](lean/GcpMobilityTx.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jipu Su ([arXiv:2612.01127](https://arxiv.org/abs/2612.01127), *GCP: A Safety-Aware, Payment-Agnostic Commerce Protocol for Automotive and Mobility Agents*) study GCP: A Safety-Aware, Payment-Agnostic Commerce Protocol for Automotive and Mobility Agents.

## Our Verified Contribution

1. **Universal commerce-escrow balance proving any mobility-agent transaction capped at authorized escrow (`spent <= cap`) settles with exact refund `cap - spent` conserving `spent + (cap - spent) = cap` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GCP Mobility-Commerce Protocol Spend-Cap Escrow Conservation) (Python `0/0/0`, `dbbe6865f1511f73`):** exact-Q/integer verification.
