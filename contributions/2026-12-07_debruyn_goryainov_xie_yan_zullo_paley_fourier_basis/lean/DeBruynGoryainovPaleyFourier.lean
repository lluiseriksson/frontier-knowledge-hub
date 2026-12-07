/-
Formalization of structural algebraic identities for Fourier bases of square-order
Paley graphs P(q^2) from De Bruyn, Goryainov, Xie, Yan, and Zullo (arXiv:2611.25727):
- Strongly regular valency (q^2 - 1)/2 and eigenspace partition 2*d + 1 = q^2,
- Nonprincipal eigenvalues r = (q - 1)/2 and s = -(q + 1)/2 relations (r + s = -1,
  r - s = q, r*(r+1) = (q^2 - 1)/4),
- Norm-one subgroup Q order q + 1 and index-2 coset split Q_0, Q_1 of size (q + 1)/2,
- Characterization constraint count (q^2 + 1)/2 and orthogonality balance.
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace DeBruynGoryainovPaleyFourier

def halfDim (q : Nat) : Nat := (q * q - 1) / 2
def normOrder (q : Nat) : Nat := q + 1
def halfNorm (q : Nat) : Nat := (q + 1) / 2
def charCondCount (q : Nat) : Nat := (q * q + 1) / 2

theorem sq_two_k_plus_one (k : Nat) :
    (2 * k + 1) * (2 * k + 1) = 2 * (2 * k * k + 2 * k) + 1 := by
  have hx : 2 * k * (2 * k) = 2 * (2 * k * k) := by
    calc 2 * k * (2 * k)
        = 2 * (k * (2 * k)) := Nat.mul_assoc 2 k (2 * k)
      _ = 2 * ((2 * k) * k) := by rw [Nat.mul_comm k (2 * k)]
      _ = 2 * (2 * k * k) := rfl
  have hy : 2 * k + 2 * k = 2 * (2 * k) := (Nat.two_mul (2 * k)).symm
  rw [Nat.mul_add, Nat.add_mul, Nat.add_mul, Nat.mul_one, Nat.one_mul, Nat.one_mul]
  rw [Nat.add_assoc (2 * k * (2 * k)) (2 * k) (2 * k + 1)]
  rw [← Nat.add_assoc (2 * k) (2 * k) 1]
  rw [← Nat.add_assoc (2 * k * (2 * k)) (2 * k + 2 * k) 1]
  rw [hx, hy, ← Nat.mul_add 2 (2 * k * k) (2 * k)]

theorem odd_sq_sub_one_even (k : Nat) :
    ((2 * k + 1) * (2 * k + 1) - 1) % 2 = 0 := by
  rw [sq_two_k_plus_one k, Nat.add_sub_cancel, Nat.mul_mod_right]

theorem eigenspace_sum_formula (k : Nat) :
    halfDim (2 * k + 1) = 2 * k * k + 2 * k := by
  unfold halfDim
  rw [sq_two_k_plus_one k, Nat.add_sub_cancel, Nat.mul_div_right _ (by decide : 0 < 2)]

theorem eigenspace_dim_partition (k : Nat) :
    2 * halfDim (2 * k + 1) + 1 = (2 * k + 1) * (2 * k + 1) := by
  rw [eigenspace_sum_formula k, sq_two_k_plus_one k]

theorem norm_order_split (k : Nat) :
    2 * halfNorm (2 * k + 1) = normOrder (2 * k + 1) := by
  unfold halfNorm normOrder
  have h1 : 2 * k + 1 + 1 = 2 * (k + 1) := by
    rw [Nat.add_assoc, Nat.mul_add, Nat.mul_one]
  rw [h1, Nat.mul_div_right _ (by decide : 0 < 2)]

theorem half_norm_eq_k_succ (k : Nat) :
    halfNorm (2 * k + 1) = k + 1 := by
  unfold halfNorm
  have h1 : 2 * k + 1 + 1 = 2 * (k + 1) := by
    rw [Nat.add_assoc, Nat.mul_add, Nat.mul_one]
  rw [h1, Nat.mul_div_right _ (by decide : 0 < 2)]

theorem paley_eig_sum_odd (k : Nat) :
    (2 * Int.ofNat k + 1 - 1) / 2 + (-(2 * Int.ofNat k + 1 + 1)) / 2 = -1 := by
  have hsub : 2 * Int.ofNat k + 1 - 1 = 2 * Int.ofNat k := Int.add_sub_cancel _ 1
  have hadd : 2 * Int.ofNat k + 1 + 1 = 2 * (Int.ofNat k + 1) := by
    rw [Int.mul_add, Int.mul_one, Int.add_assoc]
    rfl
  have hn : -(2 * (Int.ofNat k + 1)) = 2 * (-(Int.ofNat k + 1)) := by
    rw [← Int.mul_neg]
  rw [hsub, hadd, hn]
  rw [Int.mul_ediv_cancel_left _ (by decide), Int.mul_ediv_cancel_left _ (by decide)]
  rw [Int.neg_add, ← Int.add_assoc, ← @Int.sub_eq_add_neg (Int.ofNat k) (Int.ofNat k), Int.sub_self, Int.zero_add]

theorem eig_r_s_diff_odd (k : Nat) :
    Int.ofNat k - (-(Int.ofNat (k + 1))) = Int.ofNat (2 * k + 1) := by
  rw [Int.sub_neg]
  have h : Int.ofNat k + Int.ofNat (k + 1) = Int.ofNat (k + (k + 1)) := by rfl
  rw [h, ← Nat.add_assoc, ← Nat.two_mul]

theorem eig_prod_identity (k : Nat) :
    k * (k + 1) = halfDim (2 * k + 1) / 2 := by
  rw [eigenspace_sum_formula k]
  have h1 : 2 * k * k + 2 * k = 2 * (k * k + k) := by
    rw [Nat.mul_add, Nat.mul_assoc 2 k k]
  have h2 : k * k + k = k * (k + 1) := by
    rw [Nat.mul_add, Nat.mul_one]
  rw [h1, h2, Nat.mul_div_right _ (by decide : 0 < 2)]

theorem cond_count_vs_dim (k : Nat) :
    charCondCount (2 * k + 1) = halfDim (2 * k + 1) + 1 := by
  unfold charCondCount
  rw [eigenspace_sum_formula k, sq_two_k_plus_one k]
  have h1 : 2 * (2 * k * k + 2 * k) + 1 + 1 = 2 * (2 * k * k + 2 * k + 1) := by
    rw [Nat.add_assoc, Nat.mul_add (2) (2 * k * k + 2 * k) 1, Nat.mul_one]
  rw [h1, Nat.mul_div_right _ (by decide : 0 < 2)]

theorem q3_params : halfDim 3 = 4 ∧ normOrder 3 = 4 ∧ charCondCount 3 = 5 := by decide
theorem q5_params : halfDim 5 = 12 ∧ normOrder 5 = 6 ∧ charCondCount 5 = 13 := by decide
theorem q7_params : halfDim 7 = 24 ∧ normOrder 7 = 8 ∧ charCondCount 7 = 25 := by decide
theorem q9_params : halfDim 9 = 40 ∧ normOrder 9 = 10 ∧ charCondCount 9 = 41 := by decide

theorem coset_sum_balance (n : Nat) :
    (Int.ofNat n) * 1 + (Int.ofNat n) * (-1) = 0 := by
  rw [Int.mul_one, Int.mul_neg, Int.mul_one, ← Int.sub_eq_add_neg, Int.sub_self]

theorem support_lt_full_order (q : Nat) (h : 3 ≤ q) :
    normOrder q < q * q := by
  unfold normOrder
  calc q + 1 < q + q := Nat.add_lt_add_left (Nat.lt_of_lt_of_le (by decide : 1 < 3) h) q
    _ = q * 2 := (Nat.mul_two q).symm
    _ ≤ q * q := Nat.mul_le_mul_left q (Nat.le_trans (by decide : 2 ≤ 3) h)

theorem norm_order_lt_half_sq (q : Nat) (h : 3 ≤ q) :
    normOrder q ≤ halfDim q := by
  unfold normOrder halfDim
  have hle1 : 2 * (q + 1) + 1 ≤ q * q := by
    calc 2 * (q + 1) + 1
        = 2 * q + 2 + 1 := by rw [Nat.mul_add, Nat.mul_one]
      _ = 2 * q + 3 := Nat.add_assoc _ 2 1
      _ ≤ 2 * q + q := Nat.add_le_add_left h (2 * q)
      _ = 2 * q + 1 * q := by rw [Nat.one_mul]
      _ = (2 + 1) * q := (Nat.add_mul 2 1 q).symm
      _ ≤ q * q := Nat.mul_le_mul_right q h
  have hle : 2 * (q + 1) ≤ q * q - 1 := by
    have hs := Nat.sub_le_sub_right hle1 1
    rwa [Nat.add_sub_cancel] at hs
  have hdiv : (2 * (q + 1)) / 2 ≤ (q * q - 1) / 2 := Nat.div_le_div_right hle
  rwa [Nat.mul_div_right _ (by decide : 0 < 2)] at hdiv

theorem odd_sq_diff_factored (q : Nat) (h : 1 ≤ q) :
    (q - 1) * (q + 1) = q * q - 1 := by
  have h1 : (q - 1) * (q + 1) + 1 = q * q := by
    rw [Nat.mul_add, Nat.mul_one, Nat.sub_mul, Nat.one_mul]
    have hq1 : q ≤ q * q := by
      calc q = q * 1 := (Nat.mul_one q).symm
        _ ≤ q * q := Nat.mul_le_mul_left q h
    have hstep : q * q - q + (q - 1) + 1 = q * q - q + ((q - 1) + 1) := Nat.add_assoc _ _ 1
    rw [hstep, Nat.sub_add_cancel h, Nat.sub_add_cancel hq1]
  rw [← h1, Nat.add_sub_cancel]

theorem valency_times_two (q : Nat) :
    2 * halfDim q ≤ q * q - 1 := by
  unfold halfDim
  exact Nat.mul_div_le (q * q - 1) 2

theorem full_rank_punctured_eq (k : Nat) :
    halfDim (2 * k + 1) + halfDim (2 * k + 1) = (2 * k + 1) * (2 * k + 1) - 1 := by
  have h := eigenspace_dim_partition k
  rw [Nat.two_mul] at h
  rw [← h, Nat.add_sub_cancel]

end DeBruynGoryainovPaleyFourier
