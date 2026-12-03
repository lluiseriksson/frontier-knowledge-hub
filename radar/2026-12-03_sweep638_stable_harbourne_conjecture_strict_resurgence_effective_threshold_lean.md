# Sweep #638 — Stable Harbourne Conjecture and Expected Resurgence: Constructive Lean 4 Effective Stability Threshold m_0 = q*(h - 1) from Strict Resurgence rho < h & ELS Gap (`arXiv:2612.03012`)

- **Date (UTC):** 2026-12-03T04:38:57Z
- **Original author(s):** Sankhaneel Bisui, Tai Huy Ha & Dipendranath Mahato ([arXiv:2612.03012](https://arxiv.org/abs/2612.03012))
- **Contribution:** `contributions/2026-12-03_stable-harbourne-conjecture-strict-resurgence-effective-threshold-lean` (#622)
- **Verification:** Python `0/0/0` (`b7aa868d485c80ed`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Constructive Effective Stable-Harbourne Engine (Lean 4 `3/3`, `0 Classical.choice`):** proves strict resurgence `p/q < h` implies `p*m <= (h*m - h + 1)*q` for all `m >= q*(h - 1)`, plus strict ELS improvement and `h = 2` stabilization.
  - **2,470-Case Resurgence & Benchmark Ideal Audit (`0/0/0`):** audits 2,184 rational strict-resurgence cases, 280 ELS gaps, and 6 classic geometric ideal benchmarks.
