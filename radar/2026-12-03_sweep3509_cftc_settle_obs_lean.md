# Sweep #3509 — Settlement Observability under CFTC Section 16.03: Part I: What the Disclosure Record Can Identify: Constructive Lean 4 Universal clearing-record netting identity proving observable signed net position `net = L - S` plus short exposure `S` uniquely reconstructs gross long exposure `L` on `Int`, and gross volume bounds net magnitude (`L - S <= L + S` for `0 <= S`) (`arXiv:2612.01108`)

- **Date (UTC):** 2026-12-04T07:17:15Z
- **Original author(s):** Maksym Nechepurenko ([arXiv:2612.01108](https://arxiv.org/abs/2612.01108))
- **Contribution:** `contributions/2026-12-03_cftc-settle-obs-lean` (#3408)
- **Verification:** Python `0/0/0` (`8a5cd43cdd4ecd9a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal clearing-record netting identity proving observable signed net position `net = L - S` plus short exposure `S` uniquely reconstructs gross long exposure `L` on `Int`, and gross volume bounds net magnitude (`L - S <= L + S` for `0 <= S`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CFTC Section 16.03 Settlement Bilateral-Netting Identification Law) (`0/0/0`):** exact arithmetic audit (`8a5cd43cdd4ecd9a`).
