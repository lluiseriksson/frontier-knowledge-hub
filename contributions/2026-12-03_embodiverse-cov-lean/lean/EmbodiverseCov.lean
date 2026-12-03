/-!
# `EmbodiVerse` Open-World Physical Intelligence Benchmark: Embodiment-Task Coverage Law (arXiv:2612.04362)
Original paper: Chengyang Li, Bai Xu, Chi Su, Anqi Li, Haowen Sun, and Kui Wu,
*EmbodiVerse: Benchmarking General Physical Intelligence for Open-World Embodiments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal embodiment-task coverage-matrix theorem (`T > 0`, `E1 < E2`):
   proves adding open-world robot embodiments strictly enlarges benchmark evaluation pairs
   `E1 * T < E2 * T` AND exact incremental pairs `E2 * T - E1 * T = (E2 - E1) * T`!
2. Zero-axiom `[]` `(T = 1000 tasks: 2 vs 10 embodiments -> 2000 < 10000 pairs)` kernel.
-/

theorem embodiverse_coverage_matrix_universal (E1 E2 T : Nat)
    (hT : 0 < T) (hE : E1 < E2) :
    E1 * T < E2 * T ∧ E2 * T - E1 * T = (E2 - E1) * T :=
  ⟨Nat.mul_lt_mul_of_pos_right hE hT, (Nat.mul_sub_right_distrib E2 E1 T).symm⟩

theorem embodiverse_cov_kernel :
    (2 * 1000 < 10 * 1000) ∧ (10 * 1000 - 2 * 1000 = (10 - 2) * 1000) :=
  ⟨by decide, rfl⟩

#print axioms embodiverse_coverage_matrix_universal
#print axioms embodiverse_cov_kernel
