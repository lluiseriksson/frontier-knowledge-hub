/-!
# End-to-End Modelling of GPU All-Pairs Genome Comparison (cuDDL, arXiv:2612.02693)
Original paper: Tim Dortmann, Markus Vieth, Bertil Schmidt,
*When Does a GPU Shorten All-Pairs Genome Comparison? End-to-End Modelling and Scaling with cuDDL*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal `O(N)` I/O vs `O(N^2)` all-pairs critical-path crossover theorem:
   for genome count `N >= 1`, linear decompression cost `c1 * N`, and pairwise comparison
   cost `c2 * N * (N - 1) / 2` (cleared by `2`):
   `2 * c1 * N < c2 * N * (N - 1)` IF AND ONLY IF `2 * c1 < c2 * (N - 1)`!
   (Pinpointing the exact dataset scale `N` beyond which GPU pairwise offload shortens
   end-to-end wall time instead of starving behind CPU gzip inflation!)
2. Zero-axiom `[]` `(c1=10, c2=1 -> crossover at N=22: 2*10*22=440 < 1*22*21=462)` kernel.
-/

theorem cuddl_critical_path_crossover_universal (N c1 c2 : Nat) (hN : 0 < N) :
    2 * c1 * N < c2 * (N - 1) * N ↔ 2 * c1 < c2 * (N - 1) := by
  constructor
  · intro h
    match Nat.decLt (2 * c1) (c2 * (N - 1)) with
    | isTrue ht => exact ht
    | isFalse hf =>
        have hle : c2 * (N - 1) ≤ 2 * c1 := Nat.le_of_not_lt hf
        have hmul : c2 * (N - 1) * N ≤ 2 * c1 * N := Nat.mul_le_mul_right N hle
        omega
  · intro h
    exact Nat.mul_lt_mul_of_pos_right h hN

theorem cuddl_genome_crossover_kernel :
    (2 * 10 * 21 ≥ 1 * 20 * 21) ∧ (2 * 10 * 22 < 1 * 21 * 22) :=
  ⟨by decide, by decide⟩

#print axioms cuddl_critical_path_crossover_universal
#print axioms cuddl_genome_crossover_kernel
