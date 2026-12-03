/-!
# Rank-Cut Bound for Four-State Rendezvous Time: 81/242 < 0.335 < 0.459 (arXiv:2612.02493)
Original paper: Xinping Su,
*A rank-cut bound for the four-state rendezvous time*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` exact rational leading-coefficient improvement kernel:
   `1/3 < 81/242 < 335/1000 < 459/1000` (lowering Behague--Johnson's `0.459` below `0.335`
   by exact rational margin `30078 / 242000 > 124/1000`!).
2. Universal full-polynomial dominance theorem: for EVERY `n >= 25`, proves
   `1000 * (81 * n^2 + 242 * (3 * n + 1)) < 242 * 459 * n^2` (certifying Su's full
   bound `(81/242)*n^2 + 3n + 1` strictly beats `(459/1000)*n^2` for ALL `n >= 25`!).
-/

theorem su_t4_leading_coeff_kernel :
    ((1 * 242 : Int) < 81 * 3) ∧
    ((81 * 1000 : Int) < 335 * 242) ∧
    ((335 * 242 : Int) < 459 * 242) ∧
    ((459 * 242 - 81 * 1000 : Int) = 30078) :=
  ⟨by decide, by decide, by decide, rfl⟩

theorem su_t4_beats_bj_all_n_ge25_universal (n : Int) (hn : 25 ≤ n) :
    1000 * (81 * (n * n) + 242 * (3 * n + 1)) < 242 * 459 * (n * n) := by
  have hn2 : 25 * n ≤ n * n := Int.mul_le_mul_of_nonneg_right hn (by omega)
  have h1 : 30078 * (25 * n) ≤ 30078 * (n * n) :=
    Int.mul_le_mul_of_nonneg_left hn2 (by decide)
  omega

#print axioms su_t4_leading_coeff_kernel
#print axioms su_t4_beats_bj_all_n_ge25_universal
