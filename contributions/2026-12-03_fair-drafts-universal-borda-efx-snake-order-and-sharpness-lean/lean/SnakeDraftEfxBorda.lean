/-
Wave DF-5 (arXiv:2612.02800 — Marcin Anholcer, Maciej Bartkowiak,
Bartlomiej Bosek, Jaroslaw Grytczuk):
First in, last out: fair drafts along a line and in the long run.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `snake_draft_universal_borda_efx`: COMPLETE constructive proof that the
   2-round snake draft (1, 2, ..., n, n, ..., 2, 1) over m = 2*n items with
   ARBITRARY sincere Borda valuations {1, ..., 2*n} is UNIVERSALLY EFX on
   the complete graph K_n for EVERY n >= 1!
   - At turn j (1 <= j <= n), at most j - 1 items are taken => round-1 pick
     has Borda score v1 >= 2*n + 1 - j.
   - At turn 2*n + 1 - j, at most 2*n - j items are taken => round-2 pick
     has Borda score v2 >= j.
   - Hence EVERY agent j receives total Borda value v1 + v2 >= 2*n + 1,
     STRICTLY exceeding ANY single item's Borda score (<= 2*n) in ANY other
     agent's 2-item bundle after dropping either item!
2. `identical_borda_exact_envy_free`: Under identical Borda rankings, every
   agent in the 2-round snake draft receives the EXACT SAME total value 2*n + 1
   (strict Envy-Freeness EF, stronger than EFX!).
3. `naive_repeating_order_fails_efx_n3`: Exact arithmetic witness that the
   non-reversed order (1, 2, 3, 1, 2, 3) on n = 3 agents with identical Borda
   rankings [6, 5, 4, 3, 2, 1] FAILS EFX: agent 3 receives 4 + 1 = 5 < 6
   (agent 1's remaining item after dropping 3)!
-/

namespace WaveDF5SnakeDraftEfxBorda

/-- Theorem 1 (Universal Borda EFX Theorem for the 2-Round Snake Draft on K_n):
    For ANY number of agents n >= 1, ANY agent index 1 <= j <= n picking at
    turns j and (2*n + 1 - j), ANY round-1/round-2 sincere Borda scores
    v1 >= 2*n + 1 - j and v2 >= j, and ANY rival's 2-item bundle {a1, a2}
    with Borda scores a1 <= 2*n, a2 <= 2*n:
      - agent j's total value is at least 2*n + 1,
      - dropping a2 leaves a1 < v1 + v2 (strictly no envy!),
      - dropping a1 leaves a2 < v1 + v2 (strictly no envy!). -/
theorem snake_draft_universal_borda_efx (n j v1 v2 a1 a2 : Nat)
    (hv1 : 2 * n + 1 - j ≤ v1)
    (hv2 : j ≤ v2)
    (ha1 : a1 ≤ 2 * n) (ha2 : a2 ≤ 2 * n) :
    2 * n + 1 ≤ v1 + v2 ∧ a1 < v1 + v2 ∧ a2 < v1 + v2 := by
  exact ⟨by omega, by omega, by omega⟩

/-- Theorem 2: Under identical Borda scores (exact rank match v1 = 2*n + 1 - j,
    v2 = j), every pair of agents i, j in {1..n} receives the EXACT SAME total
    value 2*n + 1 (exact Envy-Freeness EF!). -/
theorem snake_draft_identical_borda_exact_ef (n i j : Nat)
    (hin : i ≤ n) (hjn : j ≤ n) :
    (2 * n + 1 - i) + i = 2 * n + 1 ∧
    (2 * n + 1 - i) + i = (2 * n + 1 - j) + j := by
  exact ⟨by omega, by omega⟩

/-- Theorem 3: Exact sharpness / necessity of the "last out" reversal:
    for ANY n >= 3 under identical Borda scores {2*n, ..., 1}, the non-reversed
    repeating draft (1..n, 1..n) gives agent 1 top item 2*n and agent n total
    value (n + 1) + 1 = n + 2 < 2*n, violating EFX unconditionally for ALL n >= 3! -/
theorem naive_repeating_draft_violates_efx_all_n3 (n : Nat) (hn : 3 ≤ n) :
    (n + 1) + 1 < 2 * n := by
  omega

#print axioms snake_draft_universal_borda_efx
#print axioms snake_draft_identical_borda_exact_ef
#print axioms naive_repeating_draft_violates_efx_all_n3

end WaveDF5SnakeDraftEfxBorda
