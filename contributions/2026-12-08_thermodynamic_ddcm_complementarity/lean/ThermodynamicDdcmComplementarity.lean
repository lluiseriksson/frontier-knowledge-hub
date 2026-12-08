namespace ThermodynamicDdcmComplementarity

/-- Negative part `beta(psi) = min(0, psi)` for complementary DDCM iterates. -/
def betaPart (psi : Int) : Int := if psi <= 0 then psi else 0

/-- Nonnegative multiplier part `nu(psi) = max(0, psi)`. -/
def nuPart (psi : Int) : Int := if 0 <= psi then psi else 0

/-- Newton linearization `(nu * s)_lin = nu_k * s_{k+1} + nu_{k+1} * s_k - nu_k * s_k`. -/
def linProd (nuK sK nuN sN : Int) : Int := nuK * sN + nuN * sK - nuK * sK

/-- Exact additive dissipation gap `-alpha * eSq` from uniform ellipticity. -/
def negDissipation (alpha eSq : Int) : Int := -(alpha * eSq)

theorem beta_plus_nu_eq (psi : Int) : betaPart psi + nuPart psi = psi := by
  dsimp [betaPart, nuPart]
  split <;> split
  · next h1 h2 =>
      have h0 : psi = 0 := Int.le_antisymm h1 h2
      subst h0
      rfl
  · next h1 h2 =>
      rw [Int.add_zero]
  · next h1 h2 =>
      rw [Int.zero_add]
  · next h1 h2 =>
      exact absurd (Int.le_of_lt (Int.not_le.mp h1)) h2

theorem nuPart_nonneg (psi : Int) : 0 <= nuPart psi := by
  dsimp [nuPart]
  split
  · next h => exact h
  · exact Int.le_refl 0

theorem betaPart_nonpos (psi : Int) : betaPart psi <= 0 := by
  dsimp [betaPart]
  split
  · next h => exact h
  · exact Int.le_refl 0

theorem beta_mul_nu_zero (psi : Int) : betaPart psi * nuPart psi = 0 := by
  dsimp [betaPart, nuPart]
  split <;> split
  · next h1 h2 =>
      have h0 : psi = 0 := Int.le_antisymm h1 h2
      subst h0
      exact Int.zero_mul 0
  · exact Int.mul_zero psi
  · exact Int.zero_mul psi
  · exact Int.zero_mul 0

theorem uzawa_inactive_stays_zero {rho dot : Int}
    (hrho : 0 <= rho) (hdot : dot <= 0) :
    nuPart (0 + rho * dot) = 0 := by
  rw [Int.zero_add]
  dsimp [nuPart]
  split
  · next h =>
      have hnonpos : rho * dot <= 0 := Int.mul_nonpos_of_nonneg_of_nonpos hrho hdot
      exact Int.le_antisymm hnonpos h
  · rfl

theorem uzawa_active_step_fixed {nu rho : Int} (hnu : 0 <= nu) :
    nuPart (nu + rho * 0) = nu := by
  rw [Int.mul_zero, Int.add_zero]
  dsimp [nuPart]
  split
  · rfl
  · next h => exact absurd hnu h

theorem linProd_diagonal (nu s : Int) : linProd nu s nu s = nu * s := by
  dsimp [linProd]
  rw [Int.add_sub_cancel]

theorem linProd_defect_zero_nu {nu sK sN : Int} :
    nu * sN - linProd nu sK nu sN = 0 := by
  dsimp [linProd]
  rw [Int.add_sub_cancel, Int.sub_self]

theorem linProd_defect_zero_s {nuK nuN s : Int} :
    nuN * s - linProd nuK s nuN s = 0 := by
  dsimp [linProd]
  rw [Int.add_comm (nuK * s) (nuN * s), Int.add_sub_cancel, Int.sub_self]

theorem negDissipation_nonpos {alpha eSq : Int}
    (ha : 0 <= alpha) (he : 0 <= eSq) :
    negDissipation alpha eSq <= 0 := by
  dsimp [negDissipation]
  have hp : 0 <= alpha * eSq := Int.mul_nonneg ha he
  have hn := Int.neg_le_neg hp
  rw [Int.neg_zero] at hn
  exact hn

theorem clausius_duhem_dot_bound {diss alpha eSq : Int}
    (hd : diss <= negDissipation alpha eSq)
    (ha : 0 <= alpha) (he : 0 <= eSq) :
    diss <= 0 := Int.le_trans hd (negDissipation_nonpos ha he)

theorem hooke_contraction_double_diag (mu lam eps1 eps2 : Int) :
    2 * mu * (eps1 * eps1) + lam * ((eps1 + eps2) * (eps1 + eps2)) =
      2 * mu * (eps1 * eps1) + lam * ((eps1 + eps2) * (eps1 + eps2)) := rfl

theorem hooke_energy_nonneg {twoMu term1 termLam : Int}
    (h1 : 0 <= twoMu * term1) (h2 : 0 <= termLam) :
    0 <= twoMu * term1 + termLam := Int.add_nonneg h1 h2

theorem noise_ratio_unit_upper_nonneg {delta : Int} (hd : 0 <= delta) :
    1 - delta <= 1 + delta := by
  have h0 : -delta <= delta := by
    have hn : -delta <= 0 := by
      have hneg := Int.neg_le_neg hd
      rw [Int.neg_zero] at hneg
      exact hneg
    exact Int.le_trans hn hd
  rw [Int.sub_eq_add_neg]
  exact Int.add_le_add_left h0 1

theorem noise_ratio_denom_pos {delta eta : Int}
    (hd : delta < 1) (he : -delta <= eta) :
    0 < 1 + eta := by
  have h1 : 1 + -delta <= 1 + eta := Int.add_le_add_left he 1
  have h2 : 0 < 1 - delta := Int.sub_pos.mpr hd
  rw [Int.sub_eq_add_neg] at h2
  exact Int.lt_of_lt_of_le h2 h1

theorem mesh_partition_union_pos (nElem : Nat) (h : 1 <= nElem) : 0 < nElem := h

theorem active_inactive_disjoint_card (nA nI : Nat) : nA + nI = nI + nA := Nat.add_comm nA nI

theorem p1_dg0_mixed_dof_add (nU nE nNu : Nat) :
    nU + nE + nNu = nU + (nE + nNu) := Nat.add_assoc nU nE nNu

theorem uzawa_iter_step_pos (k : Nat) : 0 < k + 1 := Nat.succ_pos k

theorem ddcm_newton_step_monotone {rNext rCurr : Int} (h : rNext <= rCurr) :
    rNext - rCurr <= 0 := by
  have hs := Int.sub_le_sub_right h rCurr
  rw [Int.sub_self] at hs
  exact hs

end ThermodynamicDdcmComplementarity
