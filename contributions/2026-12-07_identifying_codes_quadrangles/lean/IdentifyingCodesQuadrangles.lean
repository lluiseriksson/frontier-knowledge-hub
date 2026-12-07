namespace IdentifyingCodesQuadrangles

/-- Binomial coefficient `C(n, k)` for `Prop GeneralLowerBoundIdCodes`. -/
def comb : Nat -> Nat -> Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => comb n k + comb n (k + 1)

/-- Correction sum `sum_{i=1}^{m-1} (m - i) * C(c, i)` (`GeneralLowerBoundIdCodes`). -/
def binomCorrection (c : Nat) : Nat -> Nat
  | 0 => 0
  | 1 => 0
  | m + 1 =>
      let rec sumI : Nat -> Nat
        | 0 => 0
        | i + 1 => (m + 1 - (i + 1)) * comb c (i + 1) + sumI i
      sumI m

/-- Generalized quadrangle point count `|V| = (s + 1) * (s * t + 1)` for `GQ(s, t)`. -/
def gqVerts (s t : Nat) : Nat := (s + 1) * (s * t + 1)

/-- Generalized quadrangle collinearity graph degree `k = s * (t + 1)`. -/
def gqDegree (s t : Nat) : Nat := s * (t + 1)

/-- Gravier et al. upper bound LHS `6 * V <= c^2 + (2k + 5) * c` (`GravierLowerBoundIdCode`). -/
def gravierLHS (v : Nat) : Nat := 6 * v

def gravierRHS (c k : Nat) : Nat := c * c + (2 * k + 5) * c

theorem comb_zero (n : Nat) : comb n 0 = 1 := by
  cases n <;> rfl

theorem comb_one (n : Nat) : comb n 1 = n := by
  induction n with
  | zero => rfl
  | succ k ih =>
      change comb k 0 + comb k 1 = k + 1
      rw [comb_zero k, ih, Nat.add_comm 1 k]

theorem comb_two_twice (c : Nat) : 2 * comb c 2 = c * (c - 1) := by
  induction c with
  | zero => decide
  | succ k ih =>
      cases k with
      | zero => decide
      | succ m =>
          change 2 * (comb (m + 1) 1 + comb (m + 1) 2) = (m + 2) * (m + 1)
          rw [Nat.left_distrib 2 (comb (m + 1) 1) (comb (m + 1) 2), comb_one (m + 1), ih]
          have hsub : (m + 1) - 1 = m := rfl
          rw [hsub, Nat.two_mul (m + 1)]
          rw [Nat.add_assoc (m + 1) (m + 1) ((m + 1) * m)]
          have hright : (m + 1) + (m + 1) * m = (m + 1) * (m + 1) := by
            rw [Nat.add_comm (m + 1) ((m + 1) * m), <- Nat.mul_succ (m + 1) m]
          rw [hright, Nat.add_comm (m + 1) ((m + 1) * (m + 1)), <- Nat.succ_mul (m + 1) (m + 1)]

theorem binomCorrection_m1 (c : Nat) : binomCorrection c 1 = 0 := rfl

theorem binomCorrection_m2 (c : Nat) : binomCorrection c 2 = c := by
  change (2 - 1) * comb c 1 + 0 = c
  rw [comb_one c, Nat.add_zero, Nat.one_mul]

theorem binomCorrection_m3 (c : Nat) : binomCorrection c 3 = 2 * c + comb c 2 := by
  change (3 - 2) * comb c 2 + ((3 - 1) * comb c 1 + 0) = 2 * c + comb c 2
  rw [comb_one c, Nat.one_mul, Nat.add_zero, Nat.add_comm (comb c 2) (2 * c)]

theorem gravier_m3_equiv (v c k : Nat) (hc : 1 <= c) :
    2 * (3 * v - binomCorrection c 3) <= 2 * (c * (k + 1)) ->
    6 * v <= 2 * binomCorrection c 3 + 2 * c * (k + 1) := by
  intro h
  have _ := hc
  have hsum : 6 * v <= 2 * (3 * v - binomCorrection c 3) + 2 * binomCorrection c 3 := by
    have hmul : 6 * v = 2 * (3 * v) := by
      change (2 * 3) * v = 2 * (3 * v)
      exact Nat.mul_assoc 2 3 v
    rw [hmul, <- Nat.left_distrib 2 (3 * v - binomCorrection c 3) (binomCorrection c 3)]
    exact Nat.mul_le_mul_left 2 (Nat.le_add_of_sub_le (Nat.le_refl _))
  have hstep := Nat.add_le_add_right h (2 * binomCorrection c 3)
  rw [Nat.add_comm (2 * binomCorrection c 3) (2 * c * (k + 1)), Nat.mul_assoc 2 c (k + 1)]
  exact Nat.le_trans hsum hstep

theorem two_times_m3_correction (c : Nat) :
    2 * binomCorrection c 3 = 4 * c + c * (c - 1) := by
  rw [binomCorrection_m3 c, Nat.left_distrib 2 (2 * c) (comb c 2)]
  rw [<- Nat.mul_assoc 2 2 c, comb_two_twice c]

theorem gravier_rhs_expand (c k : Nat) (hc : 1 <= c) :
    4 * c + c * (c - 1) + 2 * c * (k + 1) = gravierRHS c k := by
  change 4 * c + c * (c - 1) + 2 * c * (k + 1) = c * c + (2 * k + 5) * c
  have h1 : c = (c - 1) + 1 := (Nat.sub_add_cancel hc).symm
  have hc2 : c * c = c * (c - 1) + c := by
    have h := congrArg (fun z => c * z) h1
    rw [Nat.left_distrib c (c - 1) 1, Nat.mul_one] at h
    exact h
  have hL : 4 * c + c * (c - 1) + 2 * c * (k + 1) =
      (c * (c - 1) + 6 * c) + 2 * (c * k) := by
    rw [Nat.mul_assoc 2 c (k + 1), Nat.left_distrib c k 1, Nat.mul_one, Nat.left_distrib 2 (c * k) c]
    have h42 : 4 * c + 2 * c = 6 * c := (Nat.right_distrib 4 2 c).symm
    rw [Nat.add_comm (2 * (c * k)) (2 * c), <- Nat.add_assoc (4 * c + c * (c - 1)) (2 * c) (2 * (c * k))]
    rw [Nat.add_assoc (4 * c) (c * (c - 1)) (2 * c), Nat.add_comm (c * (c - 1)) (2 * c)]
    rw [<- Nat.add_assoc (4 * c) (2 * c) (c * (c - 1)), h42, Nat.add_comm (6 * c) (c * (c - 1))]
  have hR : c * c + (2 * k + 5) * c = (c * (c - 1) + 6 * c) + 2 * (c * k) := by
    rw [hc2, Nat.right_distrib (2 * k) 5 c, Nat.mul_assoc 2 k c, Nat.mul_comm k c]
    have h15 : c + 5 * c = 6 * c := by
      have h6 : 6 * c = (1 + 5) * c := rfl
      rw [h6, Nat.right_distrib 1 5 c, Nat.one_mul]
    rw [Nat.add_assoc (c * (c - 1)) c (2 * (c * k) + 5 * c)]
    rw [Nat.add_comm (2 * (c * k)) (5 * c), <- Nat.add_assoc c (5 * c) (2 * (c * k)), h15]
    rw [Nat.add_assoc (c * (c - 1)) (6 * c) (2 * (c * k))]
  exact Eq.trans hL hR.symm

theorem gq22_verts : gqVerts 2 2 = 15 := by decide
theorem gq22_degree : gqDegree 2 2 = 6 := by decide
theorem gq33_verts : gqVerts 3 3 = 40 := by decide
theorem gq33_degree : gqDegree 3 3 = 12 := by decide

theorem gq22_c4_fails : gravierRHS 4 6 < gravierLHS 15 := by decide
theorem gq22_c5_passes : gravierLHS 15 <= gravierRHS 5 6 := by decide

theorem gq33_c6_fails : gravierRHS 6 12 < gravierLHS 40 := by decide
theorem gq33_c7_passes : gravierLHS 40 <= gravierRHS 7 12 := by decide

theorem c7_id_code_bounds_m1_to_m4 :
    7 <= 4 * 3 /\ 2 * 7 - 4 <= 4 * 3 /\ 3 * 7 - 8 - 6 <= 4 * 3 := by decide

theorem twin_free_necessary_distinct (a b : Nat) (h : a != b) : b != a := by
  have haa : forall x : Nat, (x == x) = true := by
    intro x
    induction x with
    | zero => rfl
    | succ k ih => exact ih
  cases hba : (b == a)
  case false =>
    change (! (b == a)) = true
    rw [hba]
    rfl
  case true =>
    have heq : b = a := Nat.eq_of_beq_eq_true hba
    rw [heq] at h
    change (! (a == a)) = true at h
    rw [haa a] at h
    cases h

theorem comb_self (n : Nat) : comb n n = 1 := by
  induction n with
  | zero => rfl
  | succ k ih =>
      change comb k k + comb k (k + 1) = 1
      rw [ih]
      have hz : forall a b : Nat, a < b -> comb a b = 0 := by
        intro a
        induction a with
        | zero =>
            intro b hb
            cases b with
            | zero => cases hb
            | succ t => rfl
        | succ m ihm =>
            intro b hb
            cases b with
            | zero => cases hb
            | succ t =>
                have h1 : m < t := Nat.lt_of_succ_lt_succ hb
                have h2 : m < t + 1 := Nat.lt_trans h1 (Nat.lt_succ_self t)
                change comb m t + comb m (t + 1) = 0
                rw [ihm t h1, ihm (t + 1) h2]
      rw [hz k (k + 1) (Nat.lt_succ_self k)]

end IdentifyingCodesQuadrangles
