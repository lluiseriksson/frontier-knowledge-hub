# Radar Sweep #283 — `arXiv:2612.00043` (Shunqi Lu): Optimal $2k$ Online Equality Filtering ($5k \to 3k \to 2k$), Prefix-Perturbed Period Recovery ($3e/6e$), Two-Tier Virtual-Rank Dictionary & Universal Packing Proofs

- **Date (UTC):** `2026-12-02`
- **Opportunity ID:** `OPP-2026-12-02-308`
- **Contribution:** `#262` — [`contributions/2026-12-02_stable_sorting_lookahead_sharp/NOTE.md`](../contributions/2026-12-02_stable_sorting_lookahead_sharp/NOTE.md)
- **Source Paper:** Shunqi Lu, *"Tight Comparison Bounds for Stable Sorting with Predicted Repetitions and Bounded Lookahead"*, [`arXiv:2612.00043`](https://arxiv.org/abs/2612.00043)
- **Milestone:** **`1,020 / 1,020` unbroken zero-`Classical.choice` Lean 4.36.0 theorem streak** across 95 consecutive Lean-formalized cycles!

## Key Results Delivered & Machine-Verified

1. **Lemma 1 (`lem:packing-peel`) & Open Question #2 (`5k -> 3k -> 2k`):**
   - Exact circle descent bound $d \le k$ (not $2k$) immediately slashes Lu's circle-peel from $b + 1 + 5k$ to $b + 1 + 3k$ with zero code changes.
   - NEW strictly-online `stackV1` ($\le b + 1 + k_- + 2k_+ \le b + 1 + 2k$, 2.5× sharper than `5k`, exact $b+1$ at $k=0$) and `stackV2` ($\le b + 1 + 2k_- + \lfloor \frac{3}{2} k_+\rfloor$), proved sound, complete, and optimal by structural induction on ALL lists in Lean 4.36.0 + exact $b=2$ minimax `(3, 4)`.
2. **Open Question #1 (Substitutions Inside First $q+1$ Records):**
   - Exact $3e$ Gap-Deviation Theorem (non-multiple gaps $\le 2e$, strict-multiple excess $\le e$, total non-$q$ gaps $\le 3e$, tight!) + universal Boyer–Moore streaming invariant ($\le 6e$ wrong-candidate repeat positions, counter $\le 3e$) + Mismatch-Horizon Cap `j_alarm` (0 wrong-period steps on position-$1$ / $(q+1)$ new-key substitutions!).
3. **Open Question #3 (Less Dictionary Work for Exact $\lg_2(Q!)$ Ranking Term):**
   - Two-Tier Merge Sort ($O(q \log q)$ word ops, exact $q k - 2^k + 1$ comparisons) + static array $A$ + dynamic rank-AVL $T$ ($\le e$ keys, `select(mid)` in $O(\log(e+1))$ word ops) achieves exact `1 * lg_2(Q!) + O(Q)` comparisons in $O(n + q\log(q+1) + e\log(Q+1)\log(e+1))$ word ops!
4. **Universal Machine-Checked Packing & Staircase Lemmas (Sec 7 line 258):**
   - Universally proved greedy `> L`-packing optimality for ALL sorted lists & ALL $L$, single-deletion ($\Delta \le 1$), width-$L$ window removal ($\Delta \le 1$), and exact period staircase $L < q t \iff 1 + \lfloor L/q\rfloor \le t$!

## Verification Summary

- **Python (`python -W error`, zero floats):** `OVERALL: ALL PASS` · SHA-256 `cf9f0ae4277d4dd4b9653e61fac7e92aa7b09a2eaff70b3e3d9476abe37556fd` (`19,530` exhaustive equality-filter instances, `690` prefix-perturbed periodic tests, `28,370` packing/staircase checks).
- **Lean 4.36.0 (`-DwarningAsError=true`):** `20 / 20` theorems, `LEAN_EXIT=0`, `5.41s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`1` axiom-free, `1` `propext`-only).
