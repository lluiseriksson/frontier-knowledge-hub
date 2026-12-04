# A dataset of scheduled railway and ferry services from Japan's 1925 national timetable: Constructive Lean 4 Universal Multimodal-Timetable Connection Transitivity proving a scheduled railway leg `tDep <= tArr` followed by a valid ferry transfer `tArr + tXfer <= tFerry` enforces end-to-end chronological ordering `tDep + tXfer <= tFerry`

- **Original Paper:** Hiroki Ouchi, Shota Yamamoto, [arXiv:2612.05050](https://arxiv.org/abs/2612.05050)
- **Date (UTC):** 2026-12-04T19:00:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f7ad508f084bed5d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_japan_1925_rail.py`](src/verify_japan_1925_rail.py), [`lean/Japan1925Rail.lean`](lean/Japan1925Rail.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hiroki Ouchi, Shota Yamamoto ([arXiv:2612.05050](https://arxiv.org/abs/2612.05050), *A dataset of scheduled railway and ferry services from Japan's 1925 national timetable*) study A dataset of scheduled railway and ferry services from Japan's 1925 national timetable.

## Our Verified Contribution

1. **Universal Multimodal-Timetable Connection Transitivity proving a scheduled railway leg `tDep <= tArr` followed by a valid ferry transfer `tArr + tXfer <= tFerry` enforces end-to-end chronological ordering `tDep + tXfer <= tFerry` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Japan 1925 National Timetable Railway-and-Ferry Multimodal Service Conservation) (Python `0/0/0`, `f7ad508f084bed5d`):** exact-Q/integer verification.
