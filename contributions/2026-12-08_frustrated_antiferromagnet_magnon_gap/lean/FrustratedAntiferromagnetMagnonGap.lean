namespace FrustratedAntiferromagnetMagnonGap

/-- Mean-field effective exchange combination `2*J1 + 4*J2 - 8*J3`. -/
def neelExchangeSum (j1 j2 j3 : Int) : Int := 2 * j1 + 4 * j2 - 8 * j3

/-- Easy-axis anisotropy plus Zeeman energy `D * Sz^2 - H * Sz`. -/
def anisoZeemanEnergy (dEff hField sz : Int) : Int := dEff * (sz * sz) - hField * sz

/-- Bilinear spin dot coupling `2 * J * (sx1*sx2 + sy1*sy2 + sz1*sz2)`. -/
def heisenbergPairEnergy (jCouple dotVal : Int) : Int := 2 * (jCouple * dotVal)

theorem neelExchangeSum_pos_cond {j1 j2 j3 : Int} (h : 8 * j3 < 2 * j1 + 4 * j2) :
    0 < neelExchangeSum j1 j2 j3 := by
  dsimp [neelExchangeSum]
  exact Int.sub_pos.mpr h

theorem neelExchangeSum_zero_frustrated (j3 : Int) :
    neelExchangeSum (2 * j3) j3 j3 = 0 := by
  dsimp [neelExchangeSum]
  rw [← Int.mul_assoc 2 2 j3]
  have h4 : (2 : Int) * 2 = 4 := rfl
  rw [h4, ← Int.add_mul 4 4 j3]
  have h8 : (4 : Int) + 4 = 8 := rfl
  rw [h8, Int.sub_self]

theorem neelExchangeSum_linear_scale (k j1 j2 j3 : Int) :
    neelExchangeSum (k * j1) (k * j2) (k * j3) = k * neelExchangeSum j1 j2 j3 := by
  dsimp [neelExchangeSum]
  rw [← Int.mul_assoc 2 k j1, Int.mul_comm 2 k, Int.mul_assoc k 2 j1]
  rw [← Int.mul_assoc 4 k j2, Int.mul_comm 4 k, Int.mul_assoc k 4 j2]
  rw [← Int.mul_assoc 8 k j3, Int.mul_comm 8 k, Int.mul_assoc k 8 j3]
  rw [← Int.mul_add k (2 * j1) (4 * j2), ← Int.mul_sub k (2 * j1 + 4 * j2) (8 * j3)]

theorem anisoZeeman_time_reversal_sum (dEff hField sz : Int) :
    anisoZeemanEnergy dEff hField sz + anisoZeemanEnergy dEff hField (-sz) =
      2 * (dEff * (sz * sz)) := by
  dsimp [anisoZeemanEnergy]
  rw [Int.neg_mul_neg sz sz, Int.mul_neg hField sz]
  rw [Int.sub_eq_add_neg (a := dEff * (sz * sz)) (b := hField * sz)]
  rw [Int.sub_eq_add_neg (a := dEff * (sz * sz)) (b := -(hField * sz)), Int.neg_neg]
  rw [Int.add_comm (dEff * (sz * sz)) (hField * sz)]
  rw [Int.add_assoc (dEff * (sz * sz)) (-(hField * sz)) (hField * sz + dEff * (sz * sz))]
  rw [← Int.add_assoc (-(hField * sz)) (hField * sz) (dEff * (sz * sz)), Int.add_left_neg, Int.zero_add]
  exact (Int.two_mul (dEff * (sz * sz))).symm

theorem anisoZeeman_zero_field (dEff sz : Int) :
    anisoZeemanEnergy dEff 0 (-sz) = anisoZeemanEnergy dEff 0 sz := by
  dsimp [anisoZeemanEnergy]
  rw [Int.zero_mul, Int.zero_mul, Int.sub_zero, Int.sub_zero, Int.neg_mul_neg]

theorem anisoZeeman_field_ordering {dEff hField sz : Int} (hh : 0 <= hField) (hs : 0 <= sz) :
    anisoZeemanEnergy dEff hField sz <= anisoZeemanEnergy dEff hField (-sz) := by
  dsimp [anisoZeemanEnergy]
  rw [Int.neg_mul_neg sz sz, Int.mul_neg hField sz]
  rw [Int.sub_eq_add_neg (a := dEff * (sz * sz)) (b := -(hField * sz)), Int.neg_neg]
  rw [Int.sub_eq_add_neg (a := dEff * (sz * sz)) (b := hField * sz)]
  have hprod : -(hField * sz) <= hField * sz := by
    have hnn : 0 <= hField * sz := Int.mul_nonneg hh hs
    have hnp : -(hField * sz) <= 0 := by
      have h1 := Int.neg_le_neg hnn
      rw [Int.neg_zero] at h1
      exact h1
    exact Int.le_trans hnp hnn
  exact Int.add_le_add_left hprod (dEff * (sz * sz))

theorem heisenbergPair_symm (jCouple dotVal : Int) :
    heisenbergPairEnergy jCouple dotVal = 2 * (dotVal * jCouple) := by
  dsimp [heisenbergPairEnergy]
  rw [Int.mul_comm jCouple dotVal]

theorem heisenbergPair_neg_exchange (jCouple dotVal : Int) :
    heisenbergPairEnergy (-jCouple) dotVal = -(heisenbergPairEnergy jCouple dotVal) := by
  dsimp [heisenbergPairEnergy]
  rw [Int.neg_mul jCouple dotVal, Int.mul_neg 2 (jCouple * dotVal)]

theorem spin_seven_halves_casimir : (7 : Nat) * (7 + 2) = 63 := rfl

theorem critical_field_bilinear_symm (ms chi : Int) : ms * chi = chi * ms :=
  Int.mul_comm ms chi

theorem magnon_gap_nonneg {eExc eGround : Int} (h : eGround <= eExc) :
    0 <= eExc - eGround := Int.sub_nonneg.mpr h

theorem neel_sublattice_antiparallel (m : Int) : m + (-m) = 0 := Int.add_right_neg m

theorem coordination_shell_count : (6 : Nat) + 12 + 8 = 26 := rfl

theorem afm_exchange_sign_flip (j s1 s2 : Int) :
    j * (-s1) * (-s2) = j * s1 * s2 := by
  rw [Int.mul_assoc j (-s1) (-s2), Int.neg_mul_neg s1 s2, ← Int.mul_assoc j s1 s2]

theorem spin_sq_nonneg (s : Int) : 0 <= s * s := by
  cases Int.le_total 0 s with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -s := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem boltzmann_denom_pos {kB : Int} (h : 0 < kB) : 0 < 3 * kB :=
  Int.mul_pos (by decide : (0 : Int) < 3) h

theorem neighbor_shell_order : (1 : Nat) < 2 /\ (2 : Nat) < 3 := by
  refine ⟨by decide, by decide⟩

theorem zeeman_gap_doubles {h s : Int} : h * s - h * (-s) = 2 * (h * s) := by
  rw [Int.mul_neg h s, Int.sub_eq_add_neg (a := h * s) (b := -(h * s)), Int.neg_neg]
  exact (Int.two_mul (h * s)).symm

theorem magnetic_field_nonneg_step {h1 h2 : Int} (h : h1 <= h2) : h1 <= h2 + 1 := by
  have h01 := Int.add_le_add_left (by decide : (0 : Int) <= 1) h2
  rw [Int.add_zero] at h01
  exact Int.le_trans h h01

theorem crystal_cubic_symmetry_axes : (3 : Nat) * 1 = 3 := rfl

end FrustratedAntiferromagnetMagnonGap
