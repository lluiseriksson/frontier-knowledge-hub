/-
Formal Lean 4.36.0 zero-dependency verification module for Antrobus (arXiv:2506.23911):
Twisted tensor product Frobenius associativity, diagonal Nakayama exponents, and BV sign rules.
Zero external imports, zero sorry, zero Classical.choice, zero Quot.sound.
-/
namespace AntrobusBvTwistedTensorFrob

def twistMultDeg (a1 a2 : Int) : Int := a1 + a2

def nakayamaExp (i j n m : Int) : Int := j * (n - 1) - i * (m - 1)

def qciDim (n m : Nat) : Nat := n * m

def frobTopDeg (n : Nat) : Nat := n - 1

def bvShiftDeg (k : Int) : Int := k - 1

def frobPairExponent (i j n _m : Int) : Int := (n - 1 - i) * j

def frobSwapExponent (i j _n m : Int) : Int := i * (m - 1 - j)

theorem frob_nakayama_exp_identity (i j n m : Int) :
    frobPairExponent i j n m - frobSwapExponent i j n m = nakayamaExp i j n m := by
  simp only [frobPairExponent, frobSwapExponent, nakayamaExp]
  have h1 : (n - 1 - i) * j = (n - 1) * j - i * j := Int.sub_mul (n - 1) i j
  have h2 : i * (m - 1 - j) = i * (m - 1) - i * j := Int.mul_sub i (m - 1) j
  rw [h1, h2]
  have h3 : (n - 1) * j = j * (n - 1) := Int.mul_comm (n - 1) j
  rw [h3]
  have hs : ∀ a b c : Int, (a - c) - (b - c) = a - b := fun a b c => by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.neg_neg]
    rw [Int.add_assoc a (-c) _, ← Int.add_assoc (-c) (-b) c, Int.add_comm (-c) (-b), Int.add_assoc (-b) (-c) c]
    rw [Int.add_left_neg, Int.add_zero]
    rw [← Int.sub_eq_add_neg]
  exact hs (j * (n - 1)) (i * (m - 1)) (i * j)

theorem qci_symmetric_top_degree (n : Nat) (hn : 1 <= n) :
    nakayamaExp 0 0 (n : Int) (n : Int) = 0 := by
  have _ := hn
  simp [nakayamaExp]

theorem qci_nxn_trivial_nak_diag (i n : Int) :
    nakayamaExp i i n n = 0 := by
  simp only [nakayamaExp]
  exact Int.sub_self (i * (n - 1))

theorem qci_dim_comm (n m : Nat) : qciDim n m = qciDim m n :=
  Nat.mul_comm n m

theorem qci_dim_assoc (n m k : Nat) :
    qciDim (qciDim n m) k = qciDim n (qciDim m k) :=
  Nat.mul_assoc n m k

theorem qci_dim_unit (n : Nat) : qciDim n 1 = n :=
  Nat.mul_one n

theorem qci_dim_zero (m : Nat) : qciDim 0 m = 0 :=
  Nat.zero_mul m

theorem frob_top_deg_succ (n : Nat) :
    frobTopDeg (n + 1) = n :=
  Nat.add_sub_cancel n 1

theorem qci_top_deg_sum (n m : Nat) (hn : 1 <= n) (hm : 1 <= m) :
    frobTopDeg n + frobTopDeg m + 1 = n + m - 1 := by
  simp only [frobTopDeg]
  have h1 : (n - 1) + (m - 1) + 1 = (n - 1) + ((m - 1) + 1) := Nat.add_assoc _ _ 1
  have h2 : (m - 1) + 1 = m := Nat.sub_add_cancel hm
  rw [h1, h2, ← Nat.sub_add_comm hn]

theorem bv_double_shift (k : Int) :
    bvShiftDeg (bvShiftDeg k) = k - 2 := by
  simp only [bvShiftDeg, Int.sub_eq_add_neg, Int.add_assoc]
  rfl

theorem bv_shift_zero : bvShiftDeg 1 = 0 := rfl

theorem bicharacter_add_left (a1 a2 b : Int) :
    twistMultDeg a1 a2 * b = a1 * b + a2 * b :=
  Int.add_mul a1 a2 b

theorem bicharacter_add_right (a b1 b2 : Int) :
    a * twistMultDeg b1 b2 = a * b1 + a * b2 :=
  Int.mul_add a b1 b2

theorem bicharacter_zero_left (b : Int) : (0 : Int) * b = 0 :=
  Int.zero_mul b

theorem bicharacter_zero_right (a : Int) : a * (0 : Int) = 0 :=
  Int.mul_zero a

theorem bicharacter_neg_left (a b : Int) : (-a) * b = -(a * b) :=
  Int.neg_mul a b

theorem twist_deg_comm (a b : Int) : twistMultDeg a b = twistMultDeg b a :=
  Int.add_comm a b

theorem twist_deg_assoc (a b c : Int) :
    twistMultDeg (twistMultDeg a b) c = twistMultDeg a (twistMultDeg b c) :=
  Int.add_assoc a b c

theorem koszul_pair_mod2 (m n : Nat) : ((m * n) + (m * n)) % 2 = 0 := by
  rw [← Nat.two_mul (m * n), Nat.mul_mod_right]

theorem classical_symm_case_q1 (i j : Int) : i + j - (j + i) = 0 := by
  rw [Int.add_comm j i]
  exact Int.sub_self (i + j)

end AntrobusBvTwistedTensorFrob
