# Quantum Private Queries in Entanglement Routing Protocols: Constructive Lean 4 Universal Oblivious-Key Secrecy Margin proving user-known key bits `kKnown < kTot` strictly preserve `1 <= kTot - kKnown` hidden database bits with exact bit conservation `kKnown + (kTot - kKnown) = kTot`

- **Original Paper:** Salvatore F. E. Oliviero, Silvia Onofri, Vittorio Giovannetti, [arXiv:2612.05522](https://arxiv.org/abs/2612.05522)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2009e581fea12102`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_q_priv_query_ent.py`](src/verify_q_priv_query_ent.py), [`lean/QPrivQueryEnt.lean`](lean/QPrivQueryEnt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Salvatore F. E. Oliviero, Silvia Onofri, Vittorio Giovannetti ([arXiv:2612.05522](https://arxiv.org/abs/2612.05522), *Quantum Private Queries in Entanglement Routing Protocols*) study Quantum Private Queries in Entanglement Routing Protocols.

## Our Verified Contribution

1. **Universal Oblivious-Key Secrecy Margin proving user-known key bits `kKnown < kTot` strictly preserve `1 <= kTot - kKnown` hidden database bits with exact bit conservation `kKnown + (kTot - kKnown) = kTot` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Entanglement-Routed Quantum Private-Query Key-Secrecy Conservation) (Python `0/0/0`, `2009e581fea12102`):** exact-Q/integer verification.
