# Ordering links in bicycle network plans: Constructive Lean 4 Universal Network-Buildout Partition proving partitioning `tot` planned bike-lane links into completed phase-1 links `built` and queued links `1 <= queued` (`built + queued = tot`) yields `built < tot` and `tot - built = queued`.

- **Original Paper:** Clément Sebastiao, Michael Szell, [arXiv:2611.37605](https://arxiv.org/abs/2611.37605)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`92b57faf8db0a265`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bike_net_ord.py`](src/verify_bike_net_ord.py), [`lean/BikeNetOrd.lean`](lean/BikeNetOrd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Clément Sebastiao, Michael Szell ([arXiv:2611.37605](https://arxiv.org/abs/2611.37605), *Ordering links in bicycle network plans*) study Ordering links in bicycle network plans.

## Our Verified Contribution

1. **Universal Network-Buildout Partition proving partitioning `tot` planned bike-lane links into completed phase-1 links `built` and queued links `1 <= queued` (`built + queued = tot`) yields `built < tot` and `tot - built = queued`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bicycle-Network Phased Link-Ordering Rollout Conservation) (Python `0/0/0`, `92b57faf8db0a265`):** exact-Q/integer verification.
