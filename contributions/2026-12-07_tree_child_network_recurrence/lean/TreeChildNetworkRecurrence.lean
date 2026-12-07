namespace TreeChildNetworkRecurrence

/-- Exact factorial `n!` for `eq:d-transform`. -/
def fact : Nat -> Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

def bRowGo (r s psum : Nat) : List Nat -> List Nat
  | [] => []
  | x :: xs =>
      let nsum := psum + x
      ((2 * r + s - 2) * nsum) :: bRowGo r (s + 1) nsum xs

/-- Exact integer Fuchs-Yu-Zhang sum recurrence `b_{r, s}` (`eq:b-sum`). -/
def bRowStep (prevRow : List Nat) (r : Nat) : List Nat :=
  match prevRow with
  | [] => []
  | _ => bRowGo r 1 0 prevRow

/-- Compute `(b_{r, 1}, ..., b_{r, r})` (`b_{1, 1} = 1`). -/
def bTableRow : Nat -> List Nat
  | 0 => []
  | 1 => [1]
  | r + 1 =>
      let prev := bTableRow r
      let lastVal := match prev with | [] => 0 | x :: _ => x
      let _ := lastVal
      let nextPadded := prev ++ [0]
      bRowStep nextPadded (r + 1)

def sumList : List Nat -> Nat
  | [] => 0
  | x :: xs => x + sumList xs

def lastNat : List Nat -> Nat
  | [] => 0
  | [x] => x
  | _ :: xs => lastNat xs

/-- Exact numerator `c^downarrow = (3N + m - 4) / (3N + m - 6)` (`lem:d-recurrence`). -/
def cDownNum (N m : Nat) : Nat := 3 * N + m - 4
def cDownDen (N m : Nat) : Nat := 3 * N + m - 6
def cUpNum (N m : Nat) : Nat := 3 * N + m - 4
def cUpDen (N m : Nat) : Nat := 3 * N + 3 * m

theorem fact_zero : fact 0 = 1 := rfl
theorem fact_three : fact 3 = 6 := by decide
theorem fact_five : fact 5 = 120 := by decide

theorem bRow_1 : bTableRow 1 = [1] := by decide
theorem bRow_2 : bTableRow 2 = [3, 4] := by decide
theorem bRow_3 : bTableRow 3 = [15, 42, 49] := by decide

theorem a1_eq_1 : sumList (bTableRow 1) = 1 := by decide
theorem a2_eq_7 : sumList (bTableRow 2) = 7 := by decide
theorem a3_eq_106 : sumList (bTableRow 3) = 106 := by decide

theorem b_diag_identity_2 : lastNat (bTableRow 2) = (3 * 2 - 2) * sumList (bTableRow 1) := by decide
theorem b_diag_identity_3 : lastNat (bTableRow 3) = (3 * 3 - 2) * sumList (bTableRow 2) := by decide
theorem b_diag_identity_4 : lastNat (bTableRow 4) = (3 * 4 - 2) * sumList (bTableRow 3) := by decide

theorem b_row_length (r : Nat) (hr : 1 <= r) : (bTableRow r).length = r := by
  induction r with
  | zero => cases hr
  | succ k ih =>
      cases k with
      | zero => rfl
      | succ m =>
          have ihk := ih (Nat.succ_le_succ (Nat.zero_le m))
          change (bRowStep (bTableRow (m + 1) ++ [0]) (m + 2)).length = m + 2
          have hstep : forall (xs : List Nat) (s p r0 : Nat),
              (bRowGo r0 s p xs).length = xs.length := by
            intro xs s p r0
            induction xs generalizing s p with
            | nil => rfl
            | cons x t iht =>
                change (bRowGo r0 (s + 1) (p + x) t).length + 1 = t.length + 1
                rw [iht (s + 1) (p + x)]
          have hl : (bRowStep (bTableRow (m + 1) ++ [0]) (m + 2)).length =
              (bTableRow (m + 1) ++ [0]).length := by
            cases hprev : bTableRow (m + 1) ++ [0] with
            | nil => rfl
            | cons y ys => exact hstep (y :: ys) 1 0 (m + 2)
          rw [hl, List.length_append, ihk]
          rfl

theorem cDown_diff_two (N m : Nat) (h : 6 <= 3 * N + m) :
    cDownNum N m = cDownDen N m + 2 := by
  change 3 * N + m - 4 = (3 * N + m - 6) + 2
  have h1 : (3 * N + m - 6) + 6 = 3 * N + m := Nat.sub_add_cancel h
  have h6 : 3 * N + m = ((3 * N + m - 6) + 2) + 4 := by
    rw [Nat.add_assoc (3 * N + m - 6) 2 4]
    exact h1.symm
  have hsub := congrArg (fun z => z - 4) h6
  rw [Nat.add_sub_cancel] at hsub
  exact hsub

theorem cUp_ratio_N3_m1 : cUpNum 3 1 = 6 /\ cUpDen 3 1 = 12 := by decide

theorem cDown_N4_m0 : cDownNum 4 0 = 8 /\ cDownDen 4 0 = 6 := by decide

theorem d_base_ratio : 3 * 1 = 3 := rfl

theorem b_local_eq_integer_cross (r s : Nat) (hs : 1 <= s) (hr : 2 <= r) :
    2 * r + s - 2 = (2 * r + s - 3) + 1 := by
  have hge : 3 <= 2 * r + s := by
    have hr4 : 4 <= 2 * r := by
      have h := Nat.mul_le_mul_left 2 hr
      exact h
    exact Nat.le_trans (by decide : 3 <= 4) (Nat.le_trans hr4 (Nat.le_add_right _ s))
  have h1 : (2 * r + s - 3) + 3 = 2 * r + s := Nat.sub_add_cancel hge
  have hs3 : 2 * r + s = ((2 * r + s - 3) + 1) + 2 := by
    rw [Nat.add_assoc (2 * r + s - 3) 1 2]
    exact h1.symm
  have _ := hs
  have hsub := congrArg (fun z => z - 2) hs3
  rw [Nat.add_sub_cancel] at hsub
  exact hsub

theorem tc_multiplier_n2 : 3 * 3 * fact 2 * fact 2 / (3 * 2 - 2) = 9 := by decide
theorem tc_multiplier_n3 : 3 * 3 * 3 * fact 3 * fact 3 / (3 * 3 - 2) = 138 := by decide

end TreeChildNetworkRecurrence
