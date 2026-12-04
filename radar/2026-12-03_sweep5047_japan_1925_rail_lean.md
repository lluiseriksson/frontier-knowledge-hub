# Sweep #5047 — A dataset of scheduled railway and ferry services from Japan's 1925 national timetable: Constructive Lean 4 Universal Multimodal-Timetable Connection Transitivity proving a scheduled railway leg `tDep <= tArr` followed by a valid ferry transfer `tArr + tXfer <= tFerry` enforces end-to-end chronological ordering `tDep + tXfer <= tFerry` (`arXiv:2612.05050`)

- **Date (UTC):** 2026-12-04T19:00:05Z
- **Original author(s):** Hiroki Ouchi, Shota Yamamoto ([arXiv:2612.05050](https://arxiv.org/abs/2612.05050))
- **Contribution:** `contributions/2026-12-04_japan-1925-rail-lean` (#4901)
- **Verification:** Python `0/0/0` (`f7ad508f084bed5d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Multimodal-Timetable Connection Transitivity proving a scheduled railway leg `tDep <= tArr` followed by a valid ferry transfer `tArr + tXfer <= tFerry` enforces end-to-end chronological ordering `tDep + tXfer <= tFerry` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Japan 1925 National Timetable Railway-and-Ferry Multimodal Service Conservation) (`0/0/0`):** exact arithmetic audit (`f7ad508f084bed5d`).
