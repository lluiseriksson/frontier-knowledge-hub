namespace MetricDimensionMinorBlowup

/-- Power of two (`2^k`). -/
def pow2 : Nat -> Nat
  | 0 => 1
  | k + 1 => 2 * pow2 k

/-- Vertex count `|V(R_k)| = 2^(k+1) + k + 1` (`subsec R_k`). -/
def rVerts (k : Nat) : Nat := pow2 (k + 1) + k + 1

/-- Edge count `|E(R_k)| = (k + 4) * 2^k + k - 3` (`subsec R_k`, `k >= 3`). -/
def rEdges (k : Nat) : Nat := (k + 4) * pow2 k + k - 3

/-- Upper bound on `mu(R_k)` given by `L = {l_1..l_k, v_1, v_2}` (`newlemma2`). -/
def rkUpper (k : Nat) : Nat := k + 2

/-- Exponential twin lower bound on `mu(R_k / e)` (`newlemma2`: `2^k - 1`). -/
def rkContractLower (k : Nat) : Nat := pow2 k - 1

/-- Exact metric dimension of `R_k / e` (`2^k - 1 + k`). -/
def rkContractExact (k : Nat) : Nat := pow2 k - 1 + k

/-- Distance indicator from `a_S` to locating coordinate `l_i` (`1` if `i in S`, else `2`). -/
def locCoord (mask i : Nat) : Nat :=
  cond ((mask / pow2 i) % 2 == 1) 1 2

theorem pow2_zero : pow2 0 = 1 := rfl
theorem pow2_three : pow2 3 = 8 := rfl

theorem rVerts_3 : rVerts 3 = 20 := by decide
theorem rEdges_3 : rEdges 3 = 56 := by decide
theorem rVerts_4 : rVerts 4 = 37 := by decide
theorem rEdges_4 : rEdges 4 = 129 := by decide

theorem rkUpper_3 : rkUpper 3 = 5 := by decide
theorem rkContractLower_3 : rkContractLower 3 = 7 := by decide
theorem rkContractExact_3 : rkContractExact 3 = 10 := by decide

theorem contract_exceeds_upper_3 : rkUpper 3 < rkContractLower 3 := by decide
theorem contract_exceeds_upper_4 : rkUpper 4 < rkContractLower 4 := by decide

theorem pow2_ge_linear_offset : forall k : Nat, k + 3 < pow2 (k + 3) := by
  intro k
  induction k with
  | zero => decide
  | succ t ih =>
      change t + 4 < 2 * pow2 (t + 3)
      have hmul : 2 * (t + 4) <= 2 * pow2 (t + 3) := Nat.mul_le_mul_left 2 ih
      have hstep : t + 4 < 2 * (t + 4) := by
        rw [Nat.two_mul]
        exact Nat.lt_add_of_pos_right (Nat.zero_lt_succ (t + 3))
      exact Nat.lt_of_lt_of_le hstep hmul

theorem pow2_contract_strict (k : Nat) (hk : 3 <= k) :
    rkUpper k < rkContractLower k := by
  cases k with
  | zero => cases hk
  | succ a =>
      cases a with
      | zero => cases (Nat.le_of_succ_le_succ hk)
      | succ b =>
          cases b with
          | zero => cases (Nat.le_of_succ_le_succ (Nat.le_of_succ_le_succ hk))
          | succ m =>
              have hge : forall u : Nat, (u + 3) + 2 < pow2 (u + 3) - 1 := by
                intro u
                induction u with
                | zero => decide
                | succ t ih =>
                    change (t + 4) + 2 < 2 * pow2 (t + 3) - 1
                    have hp : 1 <= pow2 (t + 3) :=
                      Nat.le_of_lt (Nat.lt_trans (Nat.lt_of_lt_of_le (by decide : 1 < 3) (Nat.le_add_left 3 t)) (pow2_ge_linear_offset t))
                    have hlin : (t + 4) + 2 <= 2 * ((t + 3) + 2) := by
                      rw [Nat.two_mul]
                      exact Nat.add_le_add_left (Nat.succ_le_succ (Nat.zero_le (t + 4))) ((t + 3) + 2)
                    have hdbl : 2 * ((t + 3) + 2) + 2 <= 2 * pow2 (t + 3) := by
                      have hsub : ((t + 3) + 2) + 1 <= pow2 (t + 3) - 1 := ih
                      have hsub2 : ((t + 3) + 2) + 2 <= (pow2 (t + 3) - 1) + 1 := Nat.add_le_add_right hsub 1
                      rw [Nat.sub_add_cancel hp] at hsub2
                      have hmul := Nat.mul_le_mul_left 2 hsub2
                      rw [Nat.left_distrib 2 ((t + 3) + 2) 2] at hmul
                      exact Nat.le_trans (Nat.add_le_add_left (by decide : 2 <= 2 * 2) _) hmul
                    have hcomb : ((t + 4) + 2) + 2 <= 2 * pow2 (t + 3) :=
                      Nat.le_trans (Nat.add_le_add_right hlin 2) hdbl
                    exact Nat.lt_of_succ_le (Nat.le_sub_of_add_le hcomb)
              exact hge m

theorem locCoord_range (mask i : Nat) :
    locCoord mask i = 1 \/ locCoord mask i = 2 := by
  change cond ((mask / pow2 i) % 2 == 1) 1 2 = 1 \/
    cond ((mask / pow2 i) % 2 == 1) 1 2 = 2
  cases h : ((mask / pow2 i) % 2 == 1)
  case true => exact Or.inl rfl
  case false => exact Or.inr rfl

theorem locCoord_sep_bit0 : locCoord 1 0 = 1 /\ locCoord 2 0 = 2 := by decide

theorem locCoord_sep_bit1 : locCoord 2 1 = 1 /\ locCoord 1 1 = 2 := by decide

theorem contract_twin_pair_count_step (k : Nat) :
    rkContractLower (k + 1) = 2 * rkContractLower k + 1 := by
  change pow2 (k + 1) - 1 = 2 * (pow2 k - 1) + 1
  have hp : 1 <= pow2 k := by
    induction k with
    | zero => decide
    | succ t ih =>
        change 1 <= 2 * pow2 t
        rw [Nat.two_mul]
        exact Nat.le_trans ih (Nat.le_add_right (pow2 t) (pow2 t))
  have h1 : pow2 k = (pow2 k - 1) + 1 := (Nat.sub_add_cancel hp).symm
  have hL : 2 * pow2 k = 2 * (pow2 k - 1) + 2 := by
    have hmul := congrArg (fun z => 2 * z) h1
    rw [Nat.left_distrib 2 (pow2 k - 1) 1, Nat.mul_one] at hmul
    exact hmul
  change 2 * pow2 k - 1 = 2 * (pow2 k - 1) + 1
  rw [hL]
  have ha : 2 * (pow2 k - 1) + 2 = (2 * (pow2 k - 1) + 1) + 1 := rfl
  rw [ha, Nat.add_sub_cancel]

theorem gap_at_k3 : rkContractLower 3 - rkUpper 3 = 2 := by decide

theorem gap_at_k5 : rkContractLower 5 - rkUpper 5 = 24 := by decide

theorem rVerts_step (k : Nat) :
    rVerts (k + 1) = pow2 (k + 2) + (k + 1) + 1 := rfl

end MetricDimensionMinorBlowup
