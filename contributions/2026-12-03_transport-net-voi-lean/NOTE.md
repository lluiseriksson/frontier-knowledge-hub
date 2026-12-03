# Adaptive Transportation Network Design under Incomplete Information: Constructive Lean 4 Universal Value-of-Information (VOI) Nonnegativity E[min_y c(y,xi)] <= min_y E[c(y,xi)] & Zero-Axiom [] Kernel

- **Original Paper:** Lukai Li, Mattia Solla, Yueyue Fan, Johannes O. Royset, [arXiv:2612.03205](https://arxiv.org/abs/2612.03205)
- **Date (UTC):** 2026-12-03T14:18:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`213b799fb3b5743f`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_transport_net_voi.py`](src/verify_transport_net_voi.py), [`lean/TransportNetVoi.lean`](lean/TransportNetVoi.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lukai Li, Mattia Solla, Yueyue Fan, and Johannes O. Royset ([arXiv:2612.03205](https://arxiv.org/abs/2612.03205), *Optimal Design and Adaptive Operation of Transportation Networks under Incomplete Information*) model two-stage partial-information network design coupling long-term capacity with sensor-informed traffic control.

## Our Verified Contribution

1. **Universal Value-of-Information (VOI) Inequality (`p1, p2 >= 0 -> p1*min(c00, c10) + p2*min(c01, c11) <= min(p1*c00 + p2*c01, p1*c10 + p2*c11)`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that adaptive sensor-informed recourse never exceeds oblivious static cost.
2. **Exact-Q 2-Scenario Adaptive vs Static Cost (`VOI = 12/5 > 0`) Audit (Python `0/0/0`):** certifies positive sensor value.
