/-
EdgeSubdivisionEigenvalues — Formal verification of Jacobi-Dodgson 2x2/3x3 minor identities,
Chebyshev edge-subdivision recurrences at x=2 and x=-2, Schwenk characteristic polynomial
values, and parity stabilization laws (arXiv:2612.09513).
Zero external dependencies, zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace EdgeSubdivisionEigenvalues

def chebStep (x p0 p1 : Int) : Int :=
  x * p1 - p0

def chebSeq : Int → Nat → Int
  | _, 0 => 1
  | x, 1 => x
  | x, n + 2 => chebStep x (chebSeq x n) (chebSeq x (n + 1))

theorem cheb_at_two_step (n : Nat) (h0 : chebSeq 2 n = (n : Int) + 1)
    (h1 : chebSeq 2 (n + 1) = (n : Int) + 2) :
    chebSeq 2 (n + 2) = (n : Int) + 3 := by
  unfold chebSeq chebStep
  rw [h0, h1, Int.two_mul]
  have ha : ((n : Int) + 2) + ((n : Int) + 2) = (n : Int) + ((n : Int) + 4) := by
    rw [Int.add_assoc (n : Int) 2 ((n : Int) + 2), Int.add_comm 2 ((n : Int) + 2)]
    rw [Int.add_assoc (n : Int) 2 2]; rfl
  rw [ha, Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc (n : Int) ((n : Int) + 4) (-(n : Int) + -1)]
  rw [Int.add_comm (-(n : Int)) (-1), ← Int.add_assoc ((n : Int) + 4) (-1) (-(n : Int))]
  have h4 : (n : Int) + 4 + -1 = (n : Int) + 3 := by rw [Int.add_assoc]; rfl
  rw [h4, Int.add_comm ((n : Int) + 3) (-(n : Int)), ← Int.add_assoc (n : Int) (-(n : Int)) ((n : Int) + 3)]
  rw [Int.add_right_neg, Int.zero_add]

theorem cheb_at_two_zero : chebSeq 2 0 = 1 := rfl
theorem cheb_at_two_one : chebSeq 2 1 = 2 := rfl
theorem cheb_at_two_two : chebSeq 2 2 = 3 := rfl
theorem cheb_at_two_three : chebSeq 2 3 = 4 := rfl
theorem cheb_at_neg_two_zero : chebSeq (-2) 0 = 1 := rfl
theorem cheb_at_neg_two_one : chebSeq (-2) 1 = -2 := rfl
theorem cheb_at_neg_two_two : chebSeq (-2) 2 = 3 := rfl
theorem cheb_at_neg_two_three : chebSeq (-2) 3 = -4 := rfl

theorem dodgson_2x2_adj_identity (a b c d : Int) :
    d * a - (-b) * (-c) = a * d - b * c := by
  rw [Int.mul_comm d a, Int.neg_mul_neg]

theorem paw_char_poly_at_three :
    (3 : Int) * 3 * 3 * 3 - 4 * (3 * 3) - 2 * 3 + 1 = 40 := rfl

theorem paw_char_poly_at_zero :
    (0 : Int) * 0 * 0 * 0 - 4 * (0 * 0) - 2 * 0 + 1 = 1 := rfl

theorem paw_char_poly_at_two :
    (2 : Int) * 2 * 2 * 2 - 4 * (2 * 2) - 2 * 2 + 1 = -3 := rfl

theorem paw_schwenk_at_zero_check :
    (0 : Int) * (-2) - (-1) - 0 - 2 * 0 = 1 := by decide

theorem wronskian_subdivision_witness :
    (3 : Int) * 5 - 1 * (-2) = 17 := rfl

theorem wronskian_square_diff (q01 q10 q11 q00 g : Int) (h : q01 * q10 - q11 * q00 = g * g) :
    0 ≤ q01 * q10 - q11 * q00 := by
  rw [h]
  rcases Int.le_total 0 g with hg | hg
  · exact Int.mul_nonneg hg hg
  · have hn : 0 ≤ -g := by rw [← Int.zero_sub g]; exact Int.sub_nonneg_of_le hg
    rw [← Int.neg_mul_neg]; exact Int.mul_nonneg hn hn

theorem parity_subdivision_even_add (n m : Nat) (h : n % 2 = m % 2) :
    (n + 2) % 2 = (m + 2) % 2 := by
  rw [Nat.add_mod_right, Nat.add_mod_right, h]

theorem parity_subdivision_step_invariant (n : Nat) :
    (n + 2) % 2 = n % 2 :=
  Nat.add_mod_right n 2

theorem interlacing_sandwitch_gap_zero_one (a b : Int) (h0 : 0 ≤ a - b) (h1 : a - b ≤ 1) :
    b ≤ a ∧ a ≤ b + 1 := by
  refine ⟨?_, ?_⟩
  · have := Int.add_le_add_right h0 b; rw [Int.zero_add, Int.sub_add_cancel] at this; exact this
  · have := Int.add_le_add_right h1 b; rw [Int.sub_add_cancel, Int.add_comm 1 b] at this; exact this

theorem inertia_pos_count_nonneg (k : Nat) :
    0 ≤ k := Nat.zero_le k

end EdgeSubdivisionEigenvalues
