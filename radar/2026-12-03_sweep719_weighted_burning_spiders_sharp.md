# Sweep #719 — `arXiv:2612.02839` (`weighted_burning_spiders_sharp`)

- **Date:** 2026-12-03
- **Paper:** Ali Abdoli Masinan, Ayda Ataiy, Hourieh Mehrabiun, and Mohammad Reza Rahmani, *"Vertex-Weighted Graph Burning: Bounds and Algorithms"* ([arXiv:2612.02839](https://arxiv.org/abs/2612.02839))
- **Opportunity ID:** `OPP-2026-12-03-742`
- **Lemma Ledger ID:** `LEM-2026-12-03-14775`
- **Contribution:** [`contributions/2026-12-03_weighted_burning_spiders_sharp/NOTE.md`](../contributions/2026-12-03_weighted_burning_spiders_sharp/NOTE.md)
- **SHA-256 Certificate:** `1240130fe033d6bc63c4c6d962482d5888da3f22ce9874ba643b831892ddc738`
- **Lean 4.36.0 Proof:** `20/20` theorems (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`)

## Key Verified Advances
1. **Complete Affirmative Resolution of Open Problem #1 (Weighted Spider Capacity Theorem):** Proved universally that EVERY vertex-weighted spider `T` of order `n` with max weight `W = w_max` satisfies the strictly stronger capacity bound `b_w(T) <= min{B >= 1 : cap_W(B) >= n} <= ceil(sqrt(n * W))` via an explicit `O(n log n)` Hub + Tail-Overflow algorithm (all `W >= 2` proved from scratch via Master Quadratic Identity `Delta >= 0`, Subcase 2a `F <= -1`, Subcase 2b `r0=0` & `r0>=1` contradictions; `W=1` by Bonato–Lidbetter 2019). Certified on `12,185` exhaustive spiders (`n=2..17, W=2..n`), `1,112` round-by-round simulations (up to `n=65`), and `16,378` algebraic checks.
2. **Exact Audit & Lean 4 Formalization of Core Paper Theorems:** Universally proved Thm. 2.4 (`b_q = ceil(b_w/q)`), Thm. 3.2 (`< 2*sqrt(n*w_max)`), Sec. 3 star counterexample, Lem. 4.3 (`h_B <= 3B-2`, plus `B=1..100` exact rational check), Thm. 4.5 boundary-wait refinement `M_B^bdry <= M_B`, Thm. B.1 (`6` complete multipartite exact checks), and Thm. B.4 (`120` alternating-path exact checks).
