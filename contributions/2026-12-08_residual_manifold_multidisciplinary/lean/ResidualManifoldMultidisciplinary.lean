namespace ResidualManifoldMultidisciplinary

/-- Componentwise discipline coupling residual `y - fVal`. -/
def coupResidual (y fVal : Int) : Int := y - fVal

/-- Squared residual energy `r * r`. -/
def resEnergy (r : Int) : Int := r * r

/-- Contraction residual budget `L * errPrev`. -/
def contractionBound (lip errPrev : Int) : Int := lip * errPrev

theorem coupResidual_zero_iff_eq (y fVal : Int) (h : y = fVal) :
    coupResidual y fVal = 0 := by
  dsimp [coupResidual]
  rw [h, Int.sub_self]

theorem coupResidual_antisymm (y fVal : Int) :
    coupResidual y fVal = -(coupResidual fVal y) := by
  dsimp [coupResidual]
  rw [Int.neg_sub]

theorem coupResidual_shift (y fVal shift : Int) :
    coupResidual (y + shift) (fVal + shift) = coupResidual y fVal := by
  dsimp [coupResidual]
  rw [Int.sub_eq_add_neg (a := y + shift) (b := fVal + shift), Int.neg_add (a := fVal) (b := shift)]
  rw [Int.add_assoc y shift (-fVal + -shift), Int.add_comm (-fVal) (-shift)]
  rw [← Int.add_assoc shift (-shift) (-fVal), Int.add_right_neg, Int.zero_add]
  rw [← Int.sub_eq_add_neg (a := y) (b := fVal)]

theorem resEnergy_nonneg (r : Int) : 0 <= resEnergy r := by
  dsimp [resEnergy]
  cases Int.le_total 0 r with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -r := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem resEnergy_even (r : Int) : resEnergy (-r) = resEnergy r := by
  dsimp [resEnergy]
  exact Int.neg_mul_neg r r

theorem resEnergy_zero_at_eq (y : Int) : resEnergy (coupResidual y y) = 0 := by
  rw [coupResidual_zero_iff_eq y y rfl]
  rfl

theorem contractionBound_nonneg {lip errPrev : Int} (hl : 0 <= lip) (he : 0 <= errPrev) :
    0 <= contractionBound lip errPrev := Int.mul_nonneg hl he

theorem contractionBound_monotone {lip e1 e2 : Int} (hl : 0 <= lip) (he : e1 <= e2) :
    contractionBound lip e1 <= contractionBound lip e2 :=
  Int.mul_le_mul_of_nonneg_left he hl

theorem banach_one_step_shrink {d L err : Int} (hl : 0 <= L) (hsub : L <= d) (he : 0 <= err) :
    L * err <= d * err := by
  have _ := hl
  exact Int.mul_le_mul_of_nonneg_right hsub he

theorem spectral_gap_complement {L d : Int} (h : L < d) : 0 < d - L :=
  Int.sub_pos.mpr h

theorem residual_sandwich_lower {d L err rNorm : Int}
    (hlo : (d - L) * err <= rNorm) (he : 0 <= (d - L) * err) :
    0 <= rNorm := Int.le_trans he hlo

theorem residual_sandwich_upper {rNorm d L err maxBound : Int}
    (hhi : rNorm <= (d + L) * err) (hnn : (d + L) * err <= maxBound) :
    rNorm <= maxBound := Int.le_trans hhi hnn

theorem discipline_count_pos {m : Nat} (hm : 1 <= m) : 0 < m := hm

theorem iteration_advance_pos (k : Nat) : k < k + 1 := Nat.lt_succ_self k

theorem manifold_ambient_split (dx dy : Nat) : dx <= dx + dy := Nat.le_add_right dx dy

theorem tangent_plane_residual_add (r1 r2 : Int) : r1 + r2 = r2 + r1 := Int.add_comm r1 r2

theorem active_acquisition_margin_nonneg {uBest uNext : Int} (h : uBest <= uNext) :
    0 <= uNext - uBest := Int.sub_nonneg.mpr h

theorem jacobian_diag_shift_pos {d b : Int} (hb : b < d) : 0 < d - b := Int.sub_pos.mpr hb

theorem output_surrogate_assoc (a b c : Int) : a + b + c = a + (b + c) := Int.add_assoc a b c

theorem fpi_zero_step_exact (y : Int) : y - y = 0 := Int.sub_self y

end ResidualManifoldMultidisciplinary
