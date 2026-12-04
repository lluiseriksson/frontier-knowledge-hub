# Settlement Observability under CFTC Section 16.03: Part I: What the Disclosure Record Can Identify: Constructive Lean 4 Universal clearing-record netting identity proving observable signed net position `net = L - S` plus short exposure `S` uniquely reconstructs gross long exposure `L` on `Int`, and gross volume bounds net magnitude (`L - S <= L + S` for `0 <= S`)

- **Original Paper:** Maksym Nechepurenko, [arXiv:2612.01108](https://arxiv.org/abs/2612.01108)
- **Date (UTC):** 2026-12-04T07:17:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8a5cd43cdd4ecd9a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cftc_settle_obs.py`](src/verify_cftc_settle_obs.py), [`lean/CftcSettleObs.lean`](lean/CftcSettleObs.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maksym Nechepurenko ([arXiv:2612.01108](https://arxiv.org/abs/2612.01108), *Settlement Observability under CFTC Section 16.03: Part I: What the Disclosure Record Can Identify*) study Settlement Observability under CFTC Section 16.03: Part I: What the Disclosure Record Can Identify.

## Our Verified Contribution

1. **Universal clearing-record netting identity proving observable signed net position `net = L - S` plus short exposure `S` uniquely reconstructs gross long exposure `L` on `Int`, and gross volume bounds net magnitude (`L - S <= L + S` for `0 <= S`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CFTC Section 16.03 Settlement Bilateral-Netting Identification Law) (Python `0/0/0`, `8a5cd43cdd4ecd9a`):** exact-Q/integer verification.
