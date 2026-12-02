# Sweep #425 — Improved Bounds on Half-Duplex Communication Complexity: Executable Lean 4 Verification of BOTH IP Protocols (thm:ub-ip-in-s & th:ip0) & 1-Round Tighter Even-n Bound (`arXiv:2612.00305`)

- **Date (UTC):** 2026-12-02T20:29:28Z
- **Original author(s):** Yuriy Dementiev, Artur Ignatiev, Anna Kogan, Ivan Mihajlin, Timofey Moskalenko, Varvara Prozorova, Anastasiia Salimova, Lev Shpraidun, Alexander V. Smal & Tatiana Valinurova ([arXiv:2612.00305](https://arxiv.org/abs/2612.00305))
- **Contribution:** `contributions/2026-12-02_half-duplex-ip-silence-and-zero-executable-protocols-and-tighter-bound-lean` (#408)
- **Verification:** Python `0/0/0` (`89bc8de129fa7c10`), Lean 4.36.0 `4/4` (`0 Classical.choice`)
- **Key verified results:**
  - **Complete Executable Lean 4 Verification (`4/4`, `0 Classical.choice`):** formalizes BOTH exact walkie-talkie channel semantics and proves arbitrary-length correctness for `thm:ub-ip-in-s` (`ceil(n/2) + 2` in silence model) AND `th:ip0` (first sub-linear zero-model IP protocol, including exact Stage-1 silence agreement across all `64` `(mode, a, b)` triples and full pigeonhole round bound)!
  - **1-Round Exact Integer Sharpening + `81,920`-Pair Exhaustive Simulation:** proves the exact bound `floor(7*ceil(n/2)/4) + 4 <= ceil(7n/8) + 4` strictly saves `1` round on EVERY even `n` not divisible by `8` (`75/200` for `n=1..200`), and exhaustively simulates BOTH protocols on all `81,920` pairs (`n=7` and `n=8`, `0` errors)!
