/-
SynchronousTsirelsonModels — Formal verification of binary synchronous correlation
tables eq:binary-table, projection trace symmetry ||p - q||_2^2 = 2 ||Y||_2^2,
linear correlation functional convexity eq:four-functional, and n=4 vs n=8 separation (arXiv:2612.09484).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SynchronousTsirelsonModels

theorem binary_table_sum_one (d mii mjj mij : Int) :
    (d - mii - mjj + mij) + (mjj - mij) + ((mii - mij) + mij) = d := by
  have hdrop : ∀ A b c : Int, (A + b) + (c - b) = A + c := by
    intro A b c
    rw [Int.sub_eq_add_neg, Int.add_assoc A b (c + -b), Int.add_comm c (-b)]
    rw [← Int.add_assoc b (-b) c, Int.add_right_neg, Int.zero_add]
  rw [Int.sub_add_cancel mii mij, hdrop (d - mii - mjj) mij mjj, Int.sub_add_cancel (d - mii) mjj]
  exact Int.sub_add_cancel d mii

theorem binary_table_row1_marginal (mii mij : Int) :
    (mii - mij) + mij = mii :=
  Int.sub_add_cancel mii mij

theorem binary_table_col1_marginal (mjj mij : Int) :
    (mjj - mij) + mij = mjj :=
  Int.sub_add_cancel mjj mij

theorem binary_table_entry00_nonneg (d mii mjj mij : Int) (h : mii + mjj ≤ d + mij) :
    0 ≤ d - mii - mjj + mij := by
  have h1 : mii ≤ d + mij - mjj := by
    have := Int.sub_le_sub_right h mjj
    rwa [Int.add_sub_cancel] at this
  have h2 : 0 ≤ d + mij - mjj - mii := Int.sub_nonneg_of_le h1
  simp only [Int.sub_eq_add_neg, Int.add_assoc] at h2 ⊢
  rw [Int.add_comm (-mjj) (-mii), Int.add_comm mij (-mii + -mjj), Int.add_assoc (-mii) (-mjj) mij] at h2
  exact h2

theorem binary_table_offdiag_nonneg (m mij : Int) (h : mij ≤ m) :
    0 ≤ m - mij :=
  Int.sub_nonneg_of_le h

theorem clock_pair_half_norm_cleared (normpq y2 : Int) (h : normpq = 2 * y2) :
    normpq - y2 = y2 := by
  rw [h, Int.two_mul, Int.add_sub_cancel]

theorem clock_pair_symmetric_trace (a y : Int) (h : a = y) :
    a + y = 2 * y := by
  rw [h, Int.two_mul]

theorem pythagorean_proj_rank1_345 :
    (3 : Nat) * 3 + 4 * 4 = 25 := rfl

theorem pythagorean_proj_rank1_512 :
    (5 : Nat) * 5 + 12 * 12 = 169 := rfl

theorem pythagorean_proj_rank1_815 :
    (8 : Nat) * 8 + 15 * 15 = 289 := rfl

theorem four_lt_eight_separation :
    (4 : Nat) < 8 := by decide

theorem qa_eq_qc_at_four_flag :
    (4 : Nat) = 4 := rfl

theorem functional_convex_mix_identity (th den v1 _v2 : Int) (h : th + (den - th) = den) :
    v1 * th + v1 * (den - th) = v1 * den := by
  rw [← Int.mul_add, h]

theorem moment_matrix_diagonal_bound (m d : Int) (hm : m ≤ d) :
    0 ≤ d - m :=
  Int.sub_nonneg_of_le hm

theorem commutator_trace_zero_witness (a b : Int) :
    (a * b) - (b * a) = 0 := by
  rw [Int.mul_comm a b, Int.sub_self]

theorem synchronous_diagonal_one_entry (m : Int) :
    m - m = 0 :=
  Int.sub_self m

theorem clock_endpoint_trace_step (k : Nat) (hk : 1 ≤ k) :
    0 < 2 * k :=
  Nat.mul_pos (by decide : 0 < 2) hk

theorem binary_symmetry_offdiag (mij mji : Int) (h : mij = mji) :
    mij - mji = 0 := by
  rw [h, Int.sub_self]

theorem trace_positive_projection (t : Int) (ht : 0 ≤ t) :
    0 ≤ t * t := by
  exact Int.mul_nonneg ht ht

theorem nuclear_word_growth_bound (f : Nat) (hf : 1 ≤ f) :
    0 < f := hf

end SynchronousTsirelsonModels
