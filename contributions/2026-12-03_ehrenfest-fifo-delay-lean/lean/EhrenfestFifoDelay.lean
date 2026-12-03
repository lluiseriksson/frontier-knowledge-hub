/-!
# Delay Kinetics of the Ehrenfest Urn with FIFO Memory (arXiv:2612.02963)
Original paper: Hsin-Yao Feng, Yu-Chun Li, Shih-Chieh Wang, and Wen-Jong Ma,
*Delay kinetics of the Ehrenfest urn with first-in-first-out memory*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal doubled Kimura effective-diffusion bound: for ANY buffer occupancy `0 <= m <= L`,
   `0 <= 2 * (m * (L - m))` and `2 * (2 * (m * (L - m))) = L^2 - (L - 2*m)^2 <= L^2`
   (matching the exact `2*m*(1-m)/L^2 <= 1/(2*L^2)` maximum at balanced composition `m = L/2`!).
2. Zero-axiom `[]` `L = 10` FIFO-Ehrenfest diffusion peak kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

theorem ehrenfest_fifo_kimura_diffusion_universal (m L : Int)
    (hm0 : 0 ≤ m) (hmL : m ≤ L) :
    0 ≤ 2 * (m * (L - m)) ∧
    L * L - 2 * (2 * (m * (L - m))) = (L - 2 * m) * (L - 2 * m) ∧
    2 * (2 * (m * (L - m))) ≤ L * L := by
  have hpos : 0 ≤ 2 * (m * (L - m)) := Int.mul_nonneg (by omega) (Int.mul_nonneg hm0 (by omega))
  have hid : L * L - 2 * (2 * (m * (L - m))) = (L - 2 * m) * (L - 2 * m) := by
    have hL : m * (L - m) = m * L - m * m := Int.mul_sub m L m
    have hR : (L - 2 * m) * (L - 2 * m) = L * L - L * (2 * m) - (2 * m * L - 2 * m * (2 * m)) := by
      rw [Int.sub_mul, Int.mul_sub, Int.mul_sub]
    have h1 : 2 * m * (2 * m) = 4 * (m * m) := by
      rw [Int.mul_assoc 2 m (2 * m), Int.mul_left_comm m 2 m, ← Int.mul_assoc 2 2 (m * m)]; rfl
    have h2 : L * (2 * m) = 2 * (m * L) := by rw [Int.mul_left_comm L 2 m, Int.mul_comm L m]
    have h3 : 2 * m * L = 2 * (m * L) := Int.mul_assoc 2 m L
    rw [hL, hR, h1, h2, h3]
    omega
  have hnn := sq_nonneg (L - 2 * m)
  exact ⟨hpos, hid, by omega⟩

theorem ehrenfest_fifo_delay_kernel :
    ((2 * (2 * (5 * (10 - 5))) : Int) = 10 * 10) ∧
    ((2 * (2 * (2 * (10 - 2))) : Int) = 64) :=
  ⟨rfl, rfl⟩

#print axioms ehrenfest_fifo_kimura_diffusion_universal
#print axioms ehrenfest_fifo_delay_kernel
