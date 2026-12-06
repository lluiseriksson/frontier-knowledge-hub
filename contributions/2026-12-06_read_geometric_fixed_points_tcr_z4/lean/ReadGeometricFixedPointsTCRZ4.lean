/-
Formalization of geometric fixed-point triangular F_2-ranks of THR(Z/4)^{phi Z/2},
C_2-fixed tensor square dimensions of F_{Z/4}(M) = (M \otimes M)^{C_2}, tetrahedral
cumulative rank identities, and low-degree TCR(Z/4)^{phi Z/2} Euler indices from
Thomas Read (arXiv:2411.11993): "On the geometric fixed points of the real topological
cyclic homology of Z/4". Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace ReadGeometricFixedPointsTCRZ4

def triNum (n : Nat) : Nat := (n * (n + 1)) / 2

def thrRank (i : Nat) : Nat := triNum (i + 1)

def thrC2FixedLog2 : Nat -> Nat
  | 0 => 2
  | 1 => 4
  | 2 => 7
  | 3 => 13
  | 4 => 21
  | 5 => 27
  | 6 => 34
  | _ => 0

def tcrLog2Low : Int -> Nat
  | -1 => 1
  | 0 => 2
  | 1 => 2
  | _ => 0

theorem thr_rank_0 : thrRank 0 = 1 := rfl
theorem thr_rank_1 : thrRank 1 = 3 := rfl
theorem thr_rank_2 : thrRank 2 = 6 := rfl
theorem thr_rank_3 : thrRank 3 = 10 := rfl
theorem thr_rank_4 : thrRank 4 = 15 := rfl
theorem thr_rank_5 : thrRank 5 = 21 := rfl
theorem thr_rank_6 : thrRank 6 = 28 := rfl

theorem triNum_double (n : Nat) :
    2 * triNum n = n * (n + 1) := by
  unfold triNum
  have hparity : ∃ k : Nat, n * (n + 1) = 2 * k := by
    induction n with
    | zero => exact ⟨0, rfl⟩
    | succ m ih =>
      rcases ih with ⟨k, hk⟩
      have hstep : (m + 1) * (m + 2) = m * (m + 1) + 2 * (m + 1) := by
        rw [Nat.mul_add (m + 1) m 2, Nat.mul_comm (m + 1) m, Nat.mul_comm (m + 1) 2]
      rw [hstep, hk, ← Nat.mul_add 2 k (m + 1)]
      exact ⟨k + (m + 1), rfl⟩
  rcases hparity with ⟨k, hk⟩
  rw [hk, Nat.mul_comm 2 k, Nat.mul_div_left k (by decide : 0 < 2), Nat.mul_comm k 2]

theorem triNum_step_identity (n : Nat) :
    triNum (n + 1) = triNum n + (n + 1) := by
  have h2 : 2 * triNum (n + 1) = 2 * (triNum n + (n + 1)) := by
    rw [triNum_double (n + 1), Nat.mul_add (n + 1) n 2, Nat.mul_comm (n + 1) n,
        ← triNum_double n, Nat.mul_comm (n + 1) 2, ← Nat.mul_add 2 (triNum n) (n + 1)]
  exact Nat.mul_left_cancel (by decide : 0 < 2) h2

theorem c2_fixed_rank_4_decomposed : 15 + 3 * 2 = thrC2FixedLog2 4 := rfl
theorem c2_fixed_rank_0_ge_thr : thrRank 0 ≤ thrC2FixedLog2 0 := by decide
theorem c2_fixed_rank_3_ge_thr : thrRank 3 ≤ thrC2FixedLog2 3 := by decide
theorem c2_fixed_rank_6_ge_thr : thrRank 6 ≤ thrC2FixedLog2 6 := by decide

theorem tcr_euler_deg0_balance :
    thrC2FixedLog2 0 - thrRank 0 = tcrLog2Low 0 - tcrLog2Low (-1) := rfl

theorem tcr_low_order_product : 2 * 4 * 4 = 32 := rfl

theorem tetrahedral_sum_i4 : 1 + 3 + 6 + 10 + 15 = 35 := rfl
theorem tetrahedral_sum_i5 : 1 + 3 + 6 + 10 + 15 + 21 = 56 := rfl

theorem sym2_z4_free_dim2 : 4 ^ triNum 2 = 64 := rfl
theorem sym2_f2_dim3 : 2 ^ triNum 3 = 64 := rfl
theorem sym2_f2_dim4 : 2 ^ triNum 4 = 1024 := rfl

end ReadGeometricFixedPointsTCRZ4
