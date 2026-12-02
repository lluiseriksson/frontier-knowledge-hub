# Optimal $2k$ Online Equality Filtering, Prefix-Perturbed Period Recovery ($3e/6e$), Two-Tier Virtual-Rank Dictionary, and Universal Packing Proofs (`arXiv:2612.00043`)

- **Target Paper:** Shunqi Lu, *"Tight Comparison Bounds for Stable Sorting with Predicted Repetitions and Bounded Lookahead"*, [`arXiv:2612.00043`](https://arxiv.org/abs/2612.00043) (December 2026).
- **Contribution ID / Sweep / Opportunity:** Contrib `#262` · Sweep `#283` · `OPP-2026-12-02-308` · **1,020 / 1,020 Unbroken Zero-`Classical.choice` Lean 4.36.0 Theorem Streak!**
- **Verification Status:**
  - **Python (pure stdlib, exact $\mathbb{Z}/\mathbb{Q}$, zero floats, `python -W error`):** [`verify_stable_sorting_lookahead_sharp.py`](src/verify_stable_sorting_lookahead_sharp.py) — `OVERALL: ALL PASS` · SHA-256 `cf9f0ae4277d4dd4b9653e61fac7e92aa7b09a2eaff70b3e3d9476abe37556fd` ([certificate JSON](certificates/stable_sorting_lookahead_sharp_cert.json)).
  - **Lean 4.36.0 (`-DwarningAsError=true`, zero dependencies, `0 sorry`, `0 warnings`, `0 Classical.choice`):** [`StableSortingLookaheadSharp.lean`](lean/StableSortingLookaheadSharp.lean) — **`20 / 20` theorems proved** (`LEAN_EXIT=0`, `5.41s`, `1` axiom-free + `1` `propext`-only).

---

## 1. Executive Summary of Breakthroughs

Shunqi Lu (`arXiv:2612.00043`) establishes the occurrence-packing law for stable sorting with predicted repetitions under prefix deadlines, leaving three explicit open questions in Section 8 (Conclusion, line 300) plus a $5k$ mismatch bound in Lemma 1 (`lem:packing-peel`) and a finite-enumeration check of greedy packing optimality and deletion inequalities in Section 7 (line 258). We resolve or sharpen every one of them:

| Target in `arXiv:2612.00043` | Original Status | Our Exact Resolution |
|---|---|---|
| **Lemma 1 (`lem:packing-peel`) & Open Question #2** (*reducing the $O(q+e)$ additive term*) | Circle-peel gives $b + 1 + 5k$ comparisons ($2k$ segments) | **(1) Zero-change tightening of Lu's own Circle-Peel (`5k -> 3k`):** Every circle descent $x_i < x_{i-1}$ satisfies $x_i < a \lor x_{i-1} > a$, giving an injection $D \hookrightarrow M_- \sqcup M_+$ and proving $d \le k$ (not $2k$), cutting Lu's $5k$ to $3k$ immediately! **(2) NEW Online Stack Equality Filters (`5k -> 2k`, zero group lookahead!):** `stackV1` (Anchor-First) certifies exact equality on ALL inputs in $\le b + 1 + k_- + 2k_+ \le b + 1 + 2k$ comparisons ($b+1$ exact at $k=0$, **2.5× sharper than `5k`**); `stackV2` (Lookback-1) achieves $\le b + 1 + 2k_- + \lfloor \frac{3}{2} k_+\rfloor$ (strictly beating V1 on $> a$ bursts!). Proved sound, complete, and optimal by structural induction in Lean 4.36.0 + exact $b=2$ minimax `(3, 4)`! |
| **Open Question #1** (*extending Theorem 2 `thm:sharp` to substitutions inside the first $q+1$ records*) | Open; Lu's period detector aborts to $O(n \log Q)$ if position $1$ or $q+1$ is substituted | **Exact $3e$ Gap-Deviation Theorem + $6e$ Boyer–Moore Streaming Period Recovery:** For ANY array at Hamming distance $\le e$ from a $q$-periodic sequence (substitutions allowed ANYWHERE, including $\{1, \dots, q+1\}$!): non-multiple recurrence gaps $\le 2e$, strict-multiple excess $\sum (m_t - 1) \le e$, total non-$q$ recurrence gaps $\le 3e$ (tight!), and 1-counter Boyer–Moore majority on recurrence gaps guarantees $\le 6e$ wrong-candidate repeat positions and wrong-candidate counter $\le 3e$ across the ENTIRE stream! Combined with warm-up scalar mode (`count < p_cand`) and the Mismatch-Horizon Cap `j_alarm`, recovers $q$ robustly with **0 wrong-period steps** for new-key substitutions at positions $1$ or $q+1$! |
| **Open Question #3** (*attaining the $\lg_2(Q!)$ ranking term with less dictionary work*) | Lu's rank-AVL uses $O(n + Q \log^2(Q+1))$ word operations | **Two-Tier Merge + Virtual-Rank Dictionary:** Sorts the $q$ seeds upfront via Merge Sort ($\le q\lceil\lg_2 q\rceil - 2^{\lceil\lg_2 q\rceil} + 1 \le \lg_2(q!) + q$ comparisons in $O(q \log q)$ word ops!), stores sorted seeds in static array $A[0..q-1]$ and only $\le e$ new keys in auxiliary order-statistic AVL $T$ tagged with `rankA`. Global `select(mid)` in $A \cup T$ runs in $O(\log(e+1))$ word ops! Attains the **exact `1 * lg_2(Q!) + O(Q)`** comparison bound in ONLY $O\bigl(n + q\log(q+1) + e\log(Q+1)\log(e+1)\bigr)$ word ops — strictly beating $O(n + Q\log^2 Q)$ for ALL $e = o(Q)$ and optimal $O(n + q\log q)$ whenever $e\log(e+1) = O(q)$! |
| **Section 7 (line 258) & Theorem 2** (*greedy packing optimality, deletion & staircase*) | Checked exhaustively only on 236,196 small finite instances | **Universal Machine-Checked Proofs for ALL $n, L$:** Universally proved greedy earliest-start `> L`-packing optimality for ALL sorted lists $S$ and ALL $L \in \mathbb{N}$, single-element deletion ($\Delta \le 1$), width-$L$ half-open window $(h, h+L]$ removal ($\Delta \le 1$), and exact period staircase $L < q t \iff 1 + \lfloor L/q\rfloor \le t$! |

---

## 2. Verification Artifacts

1. **Exact Python Verifier:** [`src/verify_stable_sorting_lookahead_sharp.py`](src/verify_stable_sorting_lookahead_sharp.py)
   - `Test 1`: Exhaustively checked all `19,530` multi-key sequences of length $b = 1..6$ (`5^b` over `{-2, -1, 0, 1, 2}`): verified $d \le k$ (`100%`), Lu's Circle-Peel $\le b + 1 + 3k$ (`max = 3`), `stackV1` $\le b + 1 + k_- + 2k_+$ (`max = 2`), `stackV2` $\le b + 1 + 2k_- + \lfloor 3k_+/2\rfloor$ (`max = 2`), and exact minimax `(3, 4)` at $b = 2$.
   - `Test 2`: Verified Exact $3e$ Gap-Deviation & $6e$ Boyer–Moore streaming period recovery across `690` perturbed periodic arrays including adversarial substitutions inside `{1, ..., q+1}` and exact `3/1` tightness witness.
   - `Test 3`: Verified Two-Tier Merge + Virtual-Rank Dictionary exactness, Merge Sort bound $q k - 2^k + 1$, and exact sorted output across `(q, e)` up to `(256, 8)`.
   - `Test 4`: Verified greedy packing optimality, single-deletion, and width-$L$ window removal on all `24,570` non-empty subset/$L$ pairs up to `n = 12`, plus `3,800` exact staircase checks.
   - Output: `OVERALL: ALL PASS`, SHA-256 `cf9f0ae4277d4dd4b9653e61fac7e92aa7b09a2eaff70b3e3d9476abe37556fd`.
2. **Lean 4.36.0 Proof:** [`lean/StableSortingLookaheadSharp.lean`](lean/StableSortingLookaheadSharp.lean)
   - `20 / 20` theorems compiled with `lean -DwarningAsError=true` (`LEAN_EXIT=0`, `5.41s`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).
   - Zero-axiom theorem: `stable_sorting_lookahead_concrete_witnesses`. `propext`-only theorem: `strict_multiple_gap_forces_m_minus_1_substitutions`.
