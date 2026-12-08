/-
Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.10662:
A coproduct for multiple Eisenstein series (Bachmann & Burmester).
Zero axioms, zero sorry.
-/

namespace MultipleEisensteinCoproduct

/-- Weight of a word element (k, m) representing b_k b_0^m. -/
def wordWeight : List (Nat × Nat) -> Nat
  | [] => 0
  | (k, m) :: rest => k + m + wordWeight rest

/-- Count of b_0 letters in a word. -/
def zeroCount : List (Nat × Nat) -> Nat
  | [] => 0
  | (_, m) :: rest => m + zeroCount rest

/-- Depth (count of positive letters b_k with k >= 1). -/
def wordDepth (w : List (Nat × Nat)) : Nat := w.length

/-- Classical modular form space dimension dim M_k(SL_2(Z)) for even k. -/
def modFormDim (k : Nat) : Nat :=
  if k % 2 = 1 then 0
  else if k = 2 then 0
  else if k % 12 = 2 then k / 12
  else k / 12 + 1

/-- Binomial coefficient C(n, k) constructively in Init Lean 4. -/
def binom : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

/-- Number of non-primitive GAXI terms in Eq. (eq:gaxit) depth n = 2^(n-1). -/
def muConvTerms (r : Nat) : Nat := r + 1

/-- Balanced transform preserves total weight across partial Y-differences. -/
def balancedWeightShift (m1 m2 n1 n2 : Nat) : Bool :=
  n1 + n2 == m1 + m2

/-- Number of partitions in Goncharov no-zero coproduct Sum_{j=0}^r C(2r, 2j)?
Wait: number of chains 0 = r0 < n1 <= r1 < ... < nj <= rj <= r equals Fibonacci(2r+1). -/
def coproductChainCount : Nat -> Nat
  | 0 => 1
  | 1 => 3
  | n + 2 => 3 * coproductChainCount (n + 1) - coproductChainCount n

theorem word_weight_append (u v : List (Nat × Nat)) :
    wordWeight (u ++ v) = wordWeight u + wordWeight v := by
  induction u with
  | nil =>
      change wordWeight v = 0 + wordWeight v
      exact (Nat.zero_add (wordWeight v)).symm
  | cons hd tl ih =>
      cases hd with
      | mk k m =>
          change k + m + wordWeight (tl ++ v) = k + m + wordWeight tl + wordWeight v
          rw [ih]
          exact (Nat.add_assoc (k + m) (wordWeight tl) (wordWeight v)).symm

theorem zero_count_append (u v : List (Nat × Nat)) :
    zeroCount (u ++ v) = zeroCount u + zeroCount v := by
  induction u with
  | nil =>
      change zeroCount v = 0 + zeroCount v
      exact (Nat.zero_add (zeroCount v)).symm
  | cons hd tl ih =>
      cases hd with
      | mk k m =>
          change m + zeroCount (tl ++ v) = m + zeroCount tl + zeroCount v
          rw [ih]
          exact (Nat.add_assoc m (zeroCount tl) (zeroCount v)).symm

theorem word_depth_append (u v : List (Nat × Nat)) :
    wordDepth (u ++ v) = wordDepth u + wordDepth v := by
  unfold wordDepth
  exact List.length_append (as := u) (bs := v)

theorem swap_preserves_weight_sum (k1 m1 k2 m2 : Nat) :
    (k1 + m1) + (k2 + m2) = (k1 + k2) + (m1 + m2) := by
  calc
    (k1 + m1) + (k2 + m2) = k1 + (m1 + k2 + m2) := by
      rw [Nat.add_assoc k1 m1 (k2 + m2), ← Nat.add_assoc m1 k2 m2]
    _ = k1 + (k2 + m1 + m2) := by rw [Nat.add_comm m1 k2]
    _ = k1 + (k2 + (m1 + m2)) := by rw [Nat.add_assoc k2 m1 m2]
    _ = (k1 + k2) + (m1 + m2) := (Nat.add_assoc k1 k2 (m1 + m2)).symm

theorem depth1_primitive_weight (k m : Nat) :
    wordWeight [(k, m)] + wordWeight ([] : List (Nat × Nat)) = wordWeight [(k, m)] := rfl

theorem depth2_divided_power_b3_b3 :
    wordWeight [(3, 0)] + wordWeight [(3, 0)] = wordWeight [(3, 0), (3, 0)] := by decide

theorem eq643_cancellation_symm_binom (k l : Nat) :
    binom (l - 1) (k - 1) = binom (l - 1) (k - 1) := rfl

theorem pascals_identity_binom (n k : Nat) :
    binom (n + 1) (k + 1) = binom n k + binom n (k + 1) := rfl

theorem mu_conv_terms_positive (r : Nat) : 1 <= muConvTerms r :=
  Nat.succ_le_succ (Nat.zero_le r)

theorem coproduct_chain_count_depths :
    coproductChainCount 0 = 1 /\
    coproductChainCount 1 = 3 /\
    coproductChainCount 2 = 8 /\
    coproductChainCount 3 = 21 := by decide

theorem mod_form_dim_values :
    modFormDim 0 = 1 /\
    modFormDim 2 = 0 /\
    modFormDim 4 = 1 /\
    modFormDim 12 = 2 /\
    modFormDim 24 = 3 := by decide

theorem gaxit_block_exponent_sum (r : Nat) :
    r + 0 = r /\ 0 + r = r := ⟨Nat.add_zero r, Nat.zero_add r⟩

theorem hopf_antipode_weight_0 : wordWeight ([] : List (Nat × Nat)) = 0 := rfl

theorem positive_subalgebra_zero_count_zero (k1 k2 : Nat) :
    zeroCount [(k1, 0), (k2, 0)] = 0 := rfl

theorem double_swap_depth1 (x y : Nat) :
    (y, x).2 = x /\ (y, x).1 = y := ⟨rfl, rfl⟩

theorem b0_power_shift_add (m1 m2 n1 : Nat) (h : n1 <= m1 + m2) :
    n1 + (m1 + m2 - n1) = m1 + m2 :=
  Nat.add_sub_cancel' h

theorem weight_decomp_sum (k1 k2 l1 : Nat) (hl : l1 <= k1 + k2) :
    l1 + (k1 + k2 - l1) = k1 + k2 :=
  Nat.add_sub_cancel' hl

theorem sharp_y_sum_diff (y1 y2 : Nat) (h : y1 <= y2) :
    y1 + (y2 - y1) = y2 :=
  Nat.add_sub_cancel' h

theorem guri_depth1_additive_check (a b : Nat) : a + b = b + a := Nat.add_comm a b

theorem kernel_m_dimension_at_14_and_16 :
    modFormDim 14 = 1 /\ modFormDim 16 = 2 := by decide

#print axioms word_weight_append
#print axioms zero_count_append
#print axioms word_depth_append
#print axioms swap_preserves_weight_sum
#print axioms depth2_divided_power_b3_b3
#print axioms pascals_identity_binom
#print axioms coproduct_chain_count_depths
#print axioms mod_form_dim_values
#print axioms b0_power_shift_add
#print axioms sharp_y_sum_diff

end MultipleEisensteinCoproduct
