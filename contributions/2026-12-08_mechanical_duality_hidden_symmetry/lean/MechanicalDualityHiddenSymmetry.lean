namespace MechanicalDualityHiddenSymmetry

/-- Hinge elastic energy term `lam * proj * proj`. -/
def hingeTerm (lam proj : Int) : Int := lam * (proj * proj)

/-- Maxwell-Calladine zero-mode excess `d * N - nBonds` (positive means floppy modes exceed self-stress). -/
def maxwellIndex (d N nBonds : Int) : Int := d * N - nBonds

theorem hinge_sq_nonneg (x : Int) : 0 <= x * x := by
  cases Int.le_total 0 x with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -x := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem hingeTerm_nonneg {lam : Int} (hl : 0 <= lam) (proj : Int) :
    0 <= hingeTerm lam proj := by
  dsimp [hingeTerm]
  exact Int.mul_nonneg hl (hinge_sq_nonneg proj)

theorem hingeTerm_parity_invariant (lam proj : Int) :
    hingeTerm lam (-proj) = hingeTerm lam proj := by
  dsimp [hingeTerm]
  rw [Int.neg_mul_neg proj proj]

theorem translation_zero_energy (lam ux uy uz ex ey ez : Int) :
    hingeTerm lam ((ux - ux) * ex + (uy - uy) * ey + (uz - uz) * ez) = 0 := by
  dsimp [hingeTerm]
  rw [Int.sub_self, Int.sub_self, Int.sub_self]
  rw [Int.zero_mul, Int.zero_mul, Int.zero_mul, Int.add_zero, Int.add_zero, Int.mul_zero, Int.mul_zero]

theorem duality_rot_dot_invariant (ux uy uz ex ey ez : Int) :
    uy * ey + uz * ez + (-ux) * (-ex) = ux * ex + uy * ey + uz * ez := by
  rw [Int.neg_mul_neg ux ex, Int.add_comm (uy * ey + uz * ez) (ux * ex)]
  rw [Int.add_assoc (ux * ex) (uy * ey) (uz * ez)]

theorem maxwell_isostatic_balance (d N : Int) : maxwellIndex d N (d * N) = 0 := by
  dsimp [maxwellIndex]
  exact Int.sub_self (d * N)

theorem maxwell_rigid_motion_floor {d N nB m : Int} (h : nB <= d * N - m) :
    m <= maxwellIndex d N nB := by
  dsimp [maxwellIndex]
  have ha := Int.sub_le_sub_left h (d * N)
  have hdbl : d * N - (d * N - m) = m := by
    rw [Int.sub_eq_add_neg (a := d * N) (b := d * N - m), Int.sub_eq_add_neg (a := d * N) (b := m)]
    rw [Int.neg_add (a := d * N) (b := -m), Int.neg_neg]
    rw [← Int.add_assoc (d * N) (-(d * N)) m, Int.add_right_neg, Int.zero_add]
  rw [hdbl] at ha
  exact ha

theorem maxwell_zero_vs_selfstress (nZero nSS d N nBonds : Int)
    (h : nZero - nSS = maxwellIndex d N nBonds) (hss : 0 <= nSS) (hm : 0 <= maxwellIndex d N nBonds) :
    0 <= nZero := by
  rw [← h] at hm
  have h1 := Int.add_le_add_right hm nSS
  rw [Int.zero_add, Int.sub_add_cancel] at h1
  exact Int.le_trans hss h1

theorem maxwell_dim3_isostatic (N : Int) : maxwellIndex 3 N (3 * N) = 0 :=
  maxwell_isostatic_balance 3 N

theorem hidden_symmetry_eigenvalue_degeneracy (lam1 lam2 : Int) (h : lam1 = lam2) :
    lam1 - lam2 = 0 := by
  rw [h, Int.sub_self]

theorem stiffness_matrix_symmetric_entry (lam e1 e2 : Int) :
    lam * (e1 * e2) = lam * (e2 * e1) := by
  rw [Int.mul_comm e1 e2]

theorem compatibility_equilibrium_transpose (c u f : Int) :
    (c * u) * f = u * (c * f) := by
  rw [Int.mul_comm c u, Int.mul_assoc u c f]

theorem self_dual_transformation_sq (a b : Int) :
    (a * b) * (a * b) = (a * a) * (b * b) := by
  rw [Int.mul_assoc a b (a * b)]
  have hm : b * (a * b) = a * (b * b) := by
    rw [← Int.mul_assoc b a b, Int.mul_comm b a, Int.mul_assoc a b b]
  rw [hm, ← Int.mul_assoc a a (b * b)]

theorem hinge_spring_scale_monotone {l1 l2 p : Int} (h : l1 <= l2) :
    hingeTerm l1 p <= hingeTerm l2 p := by
  dsimp [hingeTerm]
  exact Int.mul_le_mul_of_nonneg_right h (hinge_sq_nonneg p)

theorem metamaterial_zero_mode_pos {nZero : Int} (h : 6 <= nZero) : 0 < nZero :=
  Int.lt_of_lt_of_le (by decide) h

theorem bond_count_nonneg_sum (b1 b2 : Nat) : b1 <= b1 + b2 :=
  Nat.le_add_right b1 b2

theorem floppy_mode_slack_monotone {nB1 nB2 d N : Int} (h : nB1 <= nB2) :
    maxwellIndex d N nB2 <= maxwellIndex d N nB1 := by
  dsimp [maxwellIndex]
  exact Int.sub_le_sub_left h (d * N)

theorem chiral_hidden_pairing_involution (x : Int) : -(-x) = x := Int.neg_neg x

theorem elastic_energy_total_nonneg (h1 h2 : Int) (ha : 0 <= h1) (hb : 0 <= h2) :
    0 <= h1 + h2 := Int.add_nonneg ha hb

theorem rigid_3d_euclidean_dof : (3 : Nat) + 3 = 6 := rfl

end MechanicalDualityHiddenSymmetry
