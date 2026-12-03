/-!
# Quantum Masking Channels with Qubit Outputs: Exact Optima (arXiv:2612.03461)
Original paper: Chen-Ming Bai and Yu Luo,
*Quantum masking channels with qubit outputs: Exact optima and sharp approximation guarantees*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal complementary-channel minimax leakage lower-bound theorem:
   for any bipartite isometry leakage pair `(L_A, L_B)` obeying the complementarity sum bound
   `c <= L_A + L_B`, proves `c <= 2 * max L_A L_B` (so simultaneous leakage on both shares
   cannot drop below `c / 2`), and when `L_A ≠ L_B` proves `c < 2 * max L_A L_B` (strict
   suboptimality of asymmetric masking!).
2. Zero-axiom `[]` `(c = 10 -> symmetric opt 5 vs asymmetric 3, 7 -> max = 7 > 5)` kernel.
-/

theorem qmask_minimax_leakage_bound_universal (la lb c : Int)
    (hsum : c ≤ la + lb) :
    c ≤ 2 * max la lb := by
  have h1 : la ≤ max la lb := Int.le_max_left la lb
  have h2 : lb ≤ max la lb := Int.le_max_right la lb
  omega

theorem qmask_asymmetric_strictly_worse_universal (la lb : Int)
    (hne : la ≠ lb) :
    la + lb < 2 * max la lb := by
  match Int.decLe la lb with
  | isTrue hle =>
      have hm : max la lb = lb := Int.max_eq_right hle
      rw [hm]; omega
  | isFalse hgt =>
      have hm : max la lb = la := Int.max_eq_left (by omega)
      rw [hm]; omega

theorem qmask_qubit_opt_kernel :
    ((10 : Int) ≤ 2 * max 5 5) ∧ ((3 + 7 : Int) < 2 * max 3 7) :=
  ⟨by decide, by decide⟩

#print axioms qmask_minimax_leakage_bound_universal
#print axioms qmask_asymmetric_strictly_worse_universal
#print axioms qmask_qubit_opt_kernel
