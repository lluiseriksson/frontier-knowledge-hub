namespace EntropicIntersubjectiveObservables

/-- Consistency relative entropy gap `logN - sObs`. -/
def consistencyRelEnt (logN sObs : Int) : Int := logN - sObs

/-- GPT order-unit effect complement `u - e`. -/
def effectComplement (u e : Int) : Int := u - e

/-- Bipartite composition entropy capacity sum `logNA + logNB`. -/
def compositeLogCap (logNA logNB : Int) : Int := logNA + logNB

theorem consistencyRelEnt_nonneg {logN sObs : Int} (h : sObs <= logN) :
    0 <= consistencyRelEnt logN sObs := Int.sub_nonneg.mpr h

theorem consistencyRelEnt_le_max {logN sObs : Int} (hs : 0 <= sObs) :
    consistencyRelEnt logN sObs <= logN := by
  dsimp [consistencyRelEnt]
  have hn : -sObs <= 0 := by
    have t := Int.neg_le_neg hs
    rw [Int.neg_zero] at t
    exact t
  have ha := Int.add_le_add_left hn logN
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem consistencyRelEnt_max_mixed (logN : Int) :
    consistencyRelEnt logN logN = 0 := Int.sub_self logN

theorem consistencyRelEnt_pure_sharp (logN : Int) :
    consistencyRelEnt logN 0 = logN := Int.sub_zero logN

theorem entropy_reconstruct_sum (logN sObs : Int) :
    sObs + consistencyRelEnt logN sObs = logN := by
  dsimp [consistencyRelEnt]
  rw [Int.add_comm sObs (logN - sObs)]
  exact Int.sub_add_cancel logN sObs

theorem effectComplement_involution (u e : Int) :
    effectComplement u (effectComplement u e) = e := by
  dsimp [effectComplement]
  rw [Int.sub_eq_add_neg (a := u) (b := u - e)]
  rw [Int.sub_eq_add_neg (a := u) (b := e), Int.neg_add (a := u) (b := -e), Int.neg_neg]
  rw [← Int.add_assoc u (-u) e, Int.add_right_neg, Int.zero_add]

theorem effectComplement_nonneg {u e : Int} (h : e <= u) :
    0 <= effectComplement u e := Int.sub_nonneg.mpr h

theorem effectComplement_le_unit {u e : Int} (he : 0 <= e) :
    effectComplement u e <= u := by
  dsimp [effectComplement]
  have hn : -e <= 0 := by
    have t := Int.neg_le_neg he
    rw [Int.neg_zero] at t
    exact t
  have ha := Int.add_le_add_left hn u
  rw [Int.add_zero, ← Int.sub_eq_add_neg] at ha
  exact ha

theorem effectComplement_zero_is_unit (u : Int) :
    effectComplement u 0 = u := Int.sub_zero u

theorem effectComplement_unit_is_zero (u : Int) :
    effectComplement u u = 0 := Int.sub_self u

theorem compositeLogCap_comm (a b : Int) :
    compositeLogCap a b = compositeLogCap b a := Int.add_comm a b

theorem compositeLogCap_assoc (a b c : Int) :
    compositeLogCap (compositeLogCap a b) c = compositeLogCap a (compositeLogCap b c) :=
  Int.add_assoc a b c

theorem composite_entropy_additivity_pos {a b : Int} (ha : 0 <= a) (hb : 0 <= b) :
    0 <= compositeLogCap a b := Int.add_nonneg ha hb

theorem composite_product_dim_pos {nA nB : Nat} (ha : 1 <= nA) (hb : 1 <= nB) :
    0 < nA * nB := Nat.mul_pos ha hb

theorem fine_graining_monotone {hFine hCoarse : Int} (h : hFine <= hCoarse) :
    0 <= hCoarse - hFine := Int.sub_nonneg.mpr h

theorem faithful_state_min_eig_pos {lam : Int} (hl : 0 < lam) : 0 < lam := hl

theorem observable_dimension_nontrivial {n : Nat} (hn : 2 <= n) : 1 <= n :=
  Nat.le_trans (by decide : 1 <= 2) hn

theorem pure_state_frame_extension_count (m : Nat) : 0 < m + 1 := Nat.succ_pos m

theorem classical_channel_simplex_dim (k : Nat) (hk : 1 <= k) : 0 < k := hk

theorem cycle_2000_inter_cone_symm (k1 k2 : Nat) : k1 + k2 = k2 + k1 := Nat.add_comm k1 k2

end EntropicIntersubjectiveObservables
