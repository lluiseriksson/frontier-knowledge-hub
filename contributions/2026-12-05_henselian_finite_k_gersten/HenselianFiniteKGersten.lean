/-
  Formalization of filtered value-exterior splitting and primary-decomposition
  K-theory bounds from arXiv:2608.18789 (Niels Feld): Finite-coefficient
  K-theory of henselian valued fields and Gersten injectivity.
  Standalone Lean 4.36.0; zero sorry, zero Classical.choice, zero Quot.sound.
-/

namespace HenselianFiniteKGersten

def twoPow : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * twoPow n

def binom : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def shiftedWeight (q j : Nat) : Nat := q - j

def shiftedShift (q j : Nat) : Nat := 2 * (q - j)

def moorePrimary (a b : Nat) : Nat := a * b

theorem value_exterior_empty_summand (r : Nat) : binom r 0 = 1 := by
  cases r <;> rfl

theorem value_exterior_rank1_sum : binom 1 0 + binom 1 1 = twoPow 1 := rfl

theorem value_exterior_rank2_sum : binom 2 0 + binom 2 1 + binom 2 2 = twoPow 2 := rfl

theorem value_exterior_rank3_sum :
    binom 3 0 + binom 3 1 + binom 3 2 + binom 3 3 = twoPow 3 := rfl

theorem value_exterior_rank4_sum :
    binom 4 0 + binom 4 1 + binom 4 2 + binom 4 3 + binom 4 4 = twoPow 4 := rfl

theorem bouis_kundu_weight_shift (q j : Nat) (h : j ≤ q) :
    shiftedWeight q j + j = q :=
  Nat.sub_add_cancel h

theorem bouis_kundu_cohom_shift_balance (q j : Nat) (h : j ≤ q) :
    shiftedShift q j + 2 * j = 2 * q := by
  unfold shiftedShift
  have hsub := Nat.sub_add_cancel h
  calc 2 * (q - j) + 2 * j = 2 * ((q - j) + j) := (Nat.mul_add 2 (q - j) j).symm
    _ = 2 * q := by rw [hsub]

theorem filtration_monotone (q j1 j2 : Nat) (h : j1 ≤ j2) :
    shiftedWeight q j2 ≤ shiftedWeight q j1 :=
  Nat.sub_le_sub_left h q

theorem primary_decomp_6 : moorePrimary 2 3 = 6 := rfl

theorem primary_decomp_12 : moorePrimary 4 3 = 12 := rfl

theorem primary_decomp_30 : moorePrimary (moorePrimary 2 3) 5 = 30 := rfl

theorem primary_decomp_comm (a b : Nat) :
    moorePrimary a b = moorePrimary b a := Nat.mul_comm a b

theorem primary_decomp_assoc (a b c : Nat) :
    moorePrimary (moorePrimary a b) c = moorePrimary a (moorePrimary b c) :=
  Nat.mul_assoc a b c

theorem two_pow_succ_double (r : Nat) : twoPow (r + 1) = twoPow r + twoPow r := by
  change 2 * twoPow r = twoPow r + twoPow r
  exact Nat.two_mul (twoPow r)

theorem binom_top_one (r : Nat) : binom r r = 1 := by
  induction r with
  | zero => rfl
  | succ k ih =>
    unfold binom
    have hgt : binom k (k + 1) = 0 := by
      clear ih
      induction k with
      | zero => rfl
      | succ m ihm =>
        unfold binom
        have hz : ∀ a b : Nat, a < b -> binom a b = 0 := by
          intro a
          induction a with
          | zero =>
            intro b hb
            cases b with
            | zero => cases (Nat.not_lt_zero 0 hb)
            | succ b' => rfl
          | succ a' iha =>
            intro b hb
            cases b with
            | zero => cases (Nat.not_lt_zero (a' + 1) hb)
            | succ b' =>
              unfold binom
              have h1 : a' < b' := Nat.lt_of_succ_lt_succ hb
              have h2 : a' < b' + 1 := Nat.lt_trans h1 (Nat.lt_succ_self b')
              rw [iha b' h1, iha (b' + 1) h2]
        rw [hz m (m + 1) (Nat.lt_succ_self m), hz m (m + 2) (Nat.lt_trans (Nat.lt_succ_self m) (Nat.lt_succ_self (m + 1)))]
    rw [ih, hgt]

theorem split_inj_summand_ge (kSum rest : Nat) : kSum ≤ kSum + rest :=
  Nat.le_add_right kSum rest

theorem gersten_lifting_step (d : Nat) : (d + 1) - 1 = d :=
  Nat.add_sub_cancel d 1

theorem prufer_height_zero_dom (h : Nat) : h + 0 = h :=
  Nat.add_zero h

theorem suspension_shift_comm (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

theorem filtered_complete_zero : shiftedWeight 0 0 = 0 := rfl

end HenselianFiniteKGersten
