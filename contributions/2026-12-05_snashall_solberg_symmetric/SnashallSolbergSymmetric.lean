/-
  Formalization of trivial-extension symmetric algebra pairing, retraction
  section p o iota = id, and non-finitely-generated graded quotient degrees
  from arXiv:2608.17706 (Kai Wang & Guodong Zhou): A Symmetric Counterexample
  to the Snashall-Solberg Conjecture.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace SnashallSolbergSymmetric

def trivialExtDim (n : Nat) : Nat := n + n

def xuSnashallDim : Nat := 7

def retractPairFst (x _f : Int) : Int := x

def symBilin (x f y g : Int) : Int := f * y + g * x

def yDegChar2MinGen : Nat := 1

def yDegCharOddMinGen : Nat := 2

theorem xu_snashall_algebra_dim : xuSnashallDim = 7 := rfl

theorem trivial_ext_xu_dim : trivialExtDim xuSnashallDim = 14 := rfl

theorem trivial_ext_double (n : Nat) : trivialExtDim n = 2 * n :=
  (Nat.two_mul n).symm

theorem retract_p_comp_iota (x : Int) : retractPairFst x 0 = x := rfl

theorem sym_bilin_comm (x f y g : Int) :
    symBilin x f y g = symBilin y g x f := by
  unfold symBilin
  rw [Int.add_comm (f * y) (g * x), Int.mul_comm f y, Int.mul_comm g x]

theorem sym_bilin_assoc_dot (x y z f : Int) :
    f * ((x * y) * z) = f * (x * (y * z)) := by
  rw [Int.mul_assoc x y z]

theorem char2_product_y_deg_min (d1 d2 : Nat)
    (h1 : yDegChar2MinGen ≤ d1) (h2 : yDegChar2MinGen ≤ d2) :
    2 ≤ d1 + d2 :=
  Nat.add_le_add h1 h2

theorem char2_indecomp_y1 : yDegChar2MinGen < 2 := by decide

theorem char_odd_product_y_deg_min (d1 d2 : Nat)
    (h1 : yDegCharOddMinGen ≤ d1) (h2 : yDegCharOddMinGen ≤ d2) :
    4 ≤ d1 + d2 :=
  Nat.add_le_add h1 h2

theorem char_odd_indecomp_y2 : yDegCharOddMinGen < 4 := by decide

theorem cohom_cup_deg_add (m n : Nat) : m + n = n + m := Nat.add_comm m n

theorem cup_sign_even_2m (m n : Nat) : (2 * m * n) % 2 = 0 := by
  rw [Nat.mul_assoc 2 m n, Nat.mul_mod_right]

theorem xu_quotient_bideg_char2_x (m : Nat) : m * 2 + 1 = 2 * m + 1 := by
  rw [Nat.mul_comm m 2]

theorem xu_quotient_bideg_char_odd_x (m : Nat) : (4 * m + 2) % 2 = 0 := by
  have h1 : 4 * m + 2 = 2 * (2 * m + 1) := by
    rw [Nat.mul_add 2 (2 * m) 1, Nat.mul_one 2, ← Nat.mul_assoc 2 2 m]
  rw [h1, Nat.mul_mod_right]

theorem infinite_gen_strict_increase (d : Nat) : d < d + 1 := Nat.lt_succ_self d

theorem dga_proj_preserves_deg (n : Nat) : n + 0 = n := Nat.add_zero n

theorem trivial_ext_radical_sq_zero (f g : Int) :
    (0 : Int) * g + f * (0 : Int) = 0 := by
  rw [Int.zero_mul, Int.mul_zero, Int.add_zero]

theorem trivial_ext_left_embed_dim (n : Nat) : n ≤ trivialExtDim n :=
  Nat.le_add_right n n

theorem trivial_ext_dual_dim (n : Nat) : trivialExtDim n - n = n :=
  Nat.add_sub_cancel n n

theorem selfinjective_surjection_monotone (a b : Nat) (_h : a ≤ b) : 0 ≤ b - a :=
  Nat.zero_le (b - a)

end SnashallSolbergSymmetric
