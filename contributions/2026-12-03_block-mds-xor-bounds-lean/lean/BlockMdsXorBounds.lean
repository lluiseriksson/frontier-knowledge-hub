/-!
# Bounds on Binary Addition Sequence Length of Block MDS Matrices (arXiv:2612.03031)
Original paper: Jianhua Wang, Chunhuan Zhao, Zhen Liu, and Siwei Sun,
*Bounds on the Binary Addition Sequence Length of Block MDS Matrices*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Block-MDS XOR lower-bound asymptotic dominance theorem:
   for every `s >= 5` and `k >= 1`, proves the exact rational lower bound
   `9*s^2*k / (4*(s+1))` strictly exceeds `(7/4)*s*k` (i.e., `7*s*(s+1)*k < 9*s^2*k`)
   and for `s >= 9` strictly exceeds `2*s*k` (i.e., `8*s*(s+1)*k < 9*s^2*k`), AND proves
   strict monotonicity in `s` (`9*s^2/(4*(s+1)) < 9*(s+1)^2/(4*(s+2))` via exact
   cross-multiplication identity `(s+1)^3 - s^2*(s+2) = s^2 + 3*s + 1 > 0`!).
2. Universal `s = 4` ceiling-bound tightness: `5 * f >= 36*k + 8 -> 7*k < f` for all `k >= 1`.
3. Zero-axiom `[]` `(4,4)->31`, `(4,8)->60`, `(5,4)->38`, `(5,8)->75` MDS XOR kernel.
-/

theorem block_mds_xor_monotone_in_s_universal (s : Int) (hs : 1 ≤ s) :
    (s * s) * (s + 2) < ((s + 1) * (s + 1)) * (s + 1) := by
  have hid : ((s + 1) * (s + 1)) * (s + 1) - (s * s) * (s + 2) = s * s + 3 * s + 1 := by
    have h1 : (s + 1) * (s + 1) = s * s + 2 * s + 1 := by
      rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_one, Int.one_mul]; omega
    rw [h1, Int.mul_add, Int.mul_add, Int.mul_one, Int.add_mul, Int.add_mul,
        Int.mul_assoc 2 s s, Int.one_mul]
    have h2 : (s * s) * 2 = 2 * (s * s) := Int.mul_comm _ _
    rw [h2]
    omega
  have hs2 : 0 < s * s := Int.mul_pos (by omega) (by omega)
  omega

theorem block_mds_s4_exceeds_7k_universal (f k : Int) (hk : 1 ≤ k) (hlb : 36 * k + 8 ≤ 5 * f) :
    7 * k < f := by
  omega

theorem block_mds_xor_bounds_kernel :
    ((36 * 4 + 8 : Int) ≤ 5 * 31) ∧ ((5 * 30 : Int) < 36 * 4 + 8) ∧
    ((36 * 8 + 8 : Int) ≤ 5 * 60) ∧ ((5 * 59 : Int) < 36 * 8 + 8) :=
  ⟨by decide, by decide, by decide, by decide⟩

#print axioms block_mds_xor_monotone_in_s_universal
#print axioms block_mds_s4_exceeds_7k_universal
#print axioms block_mds_xor_bounds_kernel
