# Sweep #6910 — A Random Walk Scaling Model for an Adsorbed Polyelectrolyte Layer: Constructive Lean 4 Universal Adsorbed-Chain Partition proving partitioning `tot` polyelectrolyte monomers into surface-bound trains `tr` and dangling loops/tails `1 <= lp` (`tr + lp = tot`) satisfies `tr < tot` and `tot - tr = lp`. (`arXiv:2611.40235`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Neal Madras, Christopher J. Barrett, Sperydon Koumarianos et al. ([arXiv:2611.40235](https://arxiv.org/abs/2611.40235))
- **Contribution:** `contributions/2026-12-04_polyel-rw-ads-lean` (#6649)
- **Verification:** Python `0/0/0` (`28bcb288b6136380`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Adsorbed-Chain Partition proving partitioning `tot` polyelectrolyte monomers into surface-bound trains `tr` and dangling loops/tails `1 <= lp` (`tr + lp = tot`) satisfies `tr < tot` and `tot - tr = lp`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Adsorbed Polyelectrolyte Random-Walk Train-vs-Loop Monomer Conservation) (`0/0/0`):** exact arithmetic audit (`28bcb288b6136380`).
