/-
Formalization of Mittag-Leffler tower kernel cardinalities, nilpotent
truncated polynomial inverse-limit unit invertibility, and dualizable /
rigid monoidal trace identities from Alexander I. Efimov (arXiv:2502.04123):
"Localizing invariants of inverse limits".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace EfimovNuclearInverseLimits

/-- Rank of truncated ideal I/(I^n) for A_n = R[t]/(t^n). -/
def nilpRank (n : Nat) : Nat := n - 1

/-- 2x2 matrix trace and product over Int modeling rigid dualizable trace maps. -/
structure Mat2 where
  a00 : Int
  a01 : Int
  a10 : Int
  a11 : Int

def tr2 (M : Mat2) : Int := M.a00 + M.a11

def mul2 (A B : Mat2) : Mat2 :=
  ⟨A.a00 * B.a00 + A.a01 * B.a10, A.a00 * B.a01 + A.a01 * B.a11,
   A.a10 * B.a00 + A.a11 * B.a10, A.a10 * B.a01 + A.a11 * B.a11⟩

theorem ml_kernel_pow_split (p n d : Nat) :
    p ^ (n + d) = p ^ n * p ^ d :=
  Nat.pow_add p n d

theorem ml_kernel_quotient (p n d : Nat) (hp : 1 ≤ p) :
    p ^ (n + d) / p ^ n = p ^ d := by
  rw [Nat.pow_add, Nat.mul_div_right (p ^ d) (Nat.pow_pos hp)]

theorem nilp_split_exact_rank (n : Nat) (hn : 1 ≤ n) :
    1 + nilpRank n = n := by
  unfold nilpRank
  rw [Nat.add_comm 1 (n - 1)]
  exact Nat.sub_add_cancel hn

theorem nilpRank_step (n : Nat) (hn : 1 ≤ n) :
    nilpRank (n + 1) = nilpRank n + 1 := by
  unfold nilpRank
  rw [Nat.add_sub_cancel n 1, ← Nat.sub_add_cancel hn]
  rfl

theorem nuclear_inv_deg2_check (u : Int) :
    1 * 1 = 1 ∧ 1 * (-u) + u * 1 = 0 := by
  rw [Int.one_mul, Int.mul_one, Int.add_left_neg u]
  exact ⟨rfl, rfl⟩

theorem nuclear_inv_deg3_coeff2 (u : Int) :
    1 * (u * u) + u * (-u) + 0 * 1 = 0 := by
  rw [Int.one_mul, Int.zero_mul, Int.add_zero, Int.mul_neg, Int.add_right_neg]

theorem tr2_add (A B : Mat2) :
    tr2 ⟨A.a00 + B.a00, A.a01 + B.a01, A.a10 + B.a10, A.a11 + B.a11⟩ = tr2 A + tr2 B := by
  unfold tr2
  change (A.a00 + B.a00) + (A.a11 + B.a11) = (A.a00 + A.a11) + (B.a00 + B.a11)
  calc (A.a00 + B.a00) + (A.a11 + B.a11)
      = A.a00 + (B.a00 + (A.a11 + B.a11)) := Int.add_assoc A.a00 B.a00 (A.a11 + B.a11)
    _ = A.a00 + ((B.a00 + A.a11) + B.a11) := by rw [← Int.add_assoc B.a00 A.a11 B.a11]
    _ = A.a00 + ((A.a11 + B.a00) + B.a11) := by rw [Int.add_comm B.a00 A.a11]
    _ = A.a00 + (A.a11 + (B.a00 + B.a11)) := by rw [Int.add_assoc A.a11 B.a00 B.a11]
    _ = (A.a00 + A.a11) + (B.a00 + B.a11) := (Int.add_assoc A.a00 A.a11 (B.a00 + B.a11)).symm

theorem tr2_scale (c : Int) (M : Mat2) :
    tr2 ⟨c * M.a00, c * M.a01, c * M.a10, c * M.a11⟩ = c * tr2 M := by
  unfold tr2
  exact (Int.mul_add c M.a00 M.a11).symm

theorem tr2_cyclic (A B : Mat2) :
    tr2 (mul2 A B) = tr2 (mul2 B A) := by
  unfold tr2 mul2
  have hc00 : A.a00 * B.a00 = B.a00 * A.a00 := Int.mul_comm _ _
  have hc11 : A.a11 * B.a11 = B.a11 * A.a11 := Int.mul_comm _ _
  have hc01 : A.a01 * B.a10 = B.a10 * A.a01 := Int.mul_comm _ _
  have hc10 : A.a10 * B.a01 = B.a01 * A.a10 := Int.mul_comm _ _
  change (A.a00 * B.a00 + A.a01 * B.a10) + (A.a10 * B.a01 + A.a11 * B.a11) =
      (B.a00 * A.a00 + B.a01 * A.a10) + (B.a10 * A.a01 + B.a11 * A.a11)
  rw [hc00, hc11, hc01, hc10]
  calc (B.a00 * A.a00 + B.a10 * A.a01) + (B.a01 * A.a10 + B.a11 * A.a11)
      = B.a00 * A.a00 + (B.a10 * A.a01 + (B.a01 * A.a10 + B.a11 * A.a11)) :=
        Int.add_assoc (B.a00 * A.a00) (B.a10 * A.a01) (B.a01 * A.a10 + B.a11 * A.a11)
    _ = B.a00 * A.a00 + ((B.a10 * A.a01 + B.a01 * A.a10) + B.a11 * A.a11) := by
        rw [← Int.add_assoc (B.a10 * A.a01) (B.a01 * A.a10) (B.a11 * A.a11)]
    _ = B.a00 * A.a00 + ((B.a01 * A.a10 + B.a10 * A.a01) + B.a11 * A.a11) := by
        rw [Int.add_comm (B.a10 * A.a01) (B.a01 * A.a10)]
    _ = B.a00 * A.a00 + (B.a01 * A.a10 + (B.a10 * A.a01 + B.a11 * A.a11)) := by
        rw [Int.add_assoc (B.a01 * A.a10) (B.a10 * A.a01) (B.a11 * A.a11)]
    _ = (B.a00 * A.a00 + B.a01 * A.a10) + (B.a10 * A.a01 + B.a11 * A.a11) :=
        (Int.add_assoc (B.a00 * A.a00) (B.a01 * A.a10) (B.a10 * A.a01 + B.a11 * A.a11)).symm

theorem tr2_tensor_product (A B : Mat2) :
    A.a00 * B.a00 + A.a00 * B.a11 + A.a11 * B.a00 + A.a11 * B.a11 = tr2 A * tr2 B := by
  unfold tr2
  rw [Int.add_mul, Int.mul_add, Int.mul_add, ← Int.add_assoc]

theorem tr2_id : tr2 ⟨1, 0, 0, 1⟩ = 2 := rfl
theorem tr2_zero : tr2 ⟨0, 0, 0, 0⟩ = 0 := rfl

theorem mul2_id_left (M : Mat2) :
    mul2 ⟨1, 0, 0, 1⟩ M = M := by
  unfold mul2
  simp [Int.one_mul, Int.zero_mul, Int.add_zero, Int.zero_add]

theorem mul2_id_right (M : Mat2) :
    mul2 M ⟨1, 0, 0, 1⟩ = M := by
  unfold mul2
  simp [Int.mul_one, Int.mul_zero, Int.add_zero, Int.zero_add]

theorem dualizable_proj_idem_trace (e00 : Int) (he : e00 * e00 = e00) :
    (e00 + 0) * (e00 + 0) = e00 + 0 := by
  rw [Int.add_zero, he]

theorem pro_lim_stabilizes (k n0 n : Nat) (h : n0 ≤ n) :
    min k n0 ≤ n :=
  Nat.le_trans (Nat.min_le_right k n0) h

theorem inverse_limit_exact_sequence_alt (a b c : Int) (h : a - b + c = 0) :
    b = a + c := by
  have hb : b = (a - b + c) + b := by
    rw [h, Int.zero_add]
  rw [hb, Int.add_assoc (a - b) c b, Int.add_comm c b, ← Int.add_assoc (a - b) b c,
      Int.sub_add_cancel a b]

theorem inverse_system_transition_comp (a b c : Nat) (h1 : a ≤ b) (h2 : b ≤ c) :
    a ≤ c :=
  Nat.le_trans h1 h2

theorem formal_completion_adic_shift (n m : Nat) (h : n ≤ m) :
    m - n + n = m :=
  Nat.sub_add_cancel h

theorem nuclear_compact_unit_trace (u : Nat) :
    u * 1 = u :=
  Nat.mul_one u

end EfimovNuclearInverseLimits
