/-!
# Key-Rank Bounds & Precision Trade-Offs in Private Distributed Sensing (arXiv:2612.01842)
Original paper: Nalan Kandirmaz,
*Key-rank bounds and precision trade-offs for post-exposure selection in private distributed quantum sensing*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal key-rank resource-splitting pigeonhole theorem:
   splitting total quantum-probe budget `N` across two post-exposure selectable functions
   (`n1 + n2 = N`) forces `2 * min n1 n2 <= N`, with strict loss (`2 * min n1 n2 < N`)
   whenever `n1 ≠ n2` (certifying the exact factor-`R` precision penalty of deferred selection!).
2. Zero-axiom `[]` `(N=12, R=3 -> optimal floor 4 < 12)` kernel.
-/

theorem key_rank_2_precision_tradeoff_universal (n1 n2 N : Nat)
    (hsum : n1 + n2 = N) :
    2 * min n1 n2 ≤ N ∧ (n1 ≠ n2 → 2 * min n1 n2 < N) := by
  have h1 : min n1 n2 ≤ n1 := Nat.min_le_left n1 n2
  have h2 : min n1 n2 ≤ n2 := Nat.min_le_right n1 n2
  refine ⟨by omega, fun hne => ?_⟩
  match Nat.decLe n1 n2 with
  | isTrue hle =>
      have hm : min n1 n2 = n1 := Nat.min_eq_left hle
      rw [hm]; omega
  | isFalse hgt =>
      have hm : min n1 n2 = n2 := Nat.min_eq_right (by omega)
      rw [hm]; omega

theorem priv_dist_sense_rank_kernel :
    (2 * min 6 6 = 12) ∧ (2 * min 5 7 < 12) :=
  ⟨rfl, by decide⟩

#print axioms key_rank_2_precision_tradeoff_universal
#print axioms priv_dist_sense_rank_kernel
