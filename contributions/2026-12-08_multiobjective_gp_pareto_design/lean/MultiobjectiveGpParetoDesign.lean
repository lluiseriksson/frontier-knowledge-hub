namespace MultiobjectiveGpParetoDesign

/-- Posterior variance residual `kPrior - redQuad` bounded by prior kernel value. -/
def gpPostVar (kPrior redQuad : Int) : Int := kPrior - redQuad

/-- Pareto dominance on 2-condition objective pairs `(a1, a2)` weakly dominating `(b1, b2)`. -/
def weakDominates2 (a1 a2 b1 b2 : Int) : Prop := b1 <= a1 /\ b2 <= a2

/-- Feasibility margin against inequality constraint `c_i(x) >= 0`. -/
def constraintSlack (cVal cMin : Int) : Int := cVal - cMin

theorem gpPostVar_le_prior {kPrior redQuad : Int} (hr : 0 <= redQuad) :
    gpPostVar kPrior redQuad <= kPrior := by
  dsimp [gpPostVar]
  have h1 := Int.sub_le_sub_left hr kPrior
  rw [Int.sub_zero] at h1
  exact h1

theorem gpPostVar_nonneg {kPrior redQuad : Int} (h : redQuad <= kPrior) :
    0 <= gpPostVar kPrior redQuad := by
  dsimp [gpPostVar]
  exact Int.sub_nonneg.mpr h

theorem gpPostVar_monotone_shrink {kPrior r1 r2 : Int} (h : r1 <= r2) :
    gpPostVar kPrior r2 <= gpPostVar kPrior r1 := by
  dsimp [gpPostVar]
  exact Int.sub_le_sub_left h kPrior

theorem gpPostVar_zero_info (kPrior : Int) : gpPostVar kPrior 0 = kPrior := by
  dsimp [gpPostVar]
  exact Int.sub_zero kPrior

theorem weakDominates2_refl (a1 a2 : Int) : weakDominates2 a1 a2 a1 a2 :=
  ⟨Int.le_refl a1, Int.le_refl a2⟩

theorem weakDominates2_trans {a1 a2 b1 b2 c1 c2 : Int}
    (hab : weakDominates2 a1 a2 b1 b2) (hbc : weakDominates2 b1 b2 c1 c2) :
    weakDominates2 a1 a2 c1 c2 :=
  ⟨Int.le_trans hbc.1 hab.1, Int.le_trans hbc.2 hab.2⟩

theorem weakDominates2_antisymm_sum {a1 a2 b1 b2 : Int}
    (hab : weakDominates2 a1 a2 b1 b2) (hba : weakDominates2 b1 b2 a1 a2) :
    a1 = b1 /\ a2 = b2 :=
  ⟨Int.le_antisymm hba.1 hab.1, Int.le_antisymm hba.2 hab.2⟩

theorem weakDominates2_shift {a1 a2 b1 b2 c1 c2 : Int}
    (h : weakDominates2 a1 a2 b1 b2) :
    weakDominates2 (a1 + c1) (a2 + c2) (b1 + c1) (b2 + c2) :=
  ⟨Int.add_le_add_right h.1 c1, Int.add_le_add_right h.2 c2⟩

theorem weakDominates2_scale {k a1 a2 b1 b2 : Int} (hk : 0 <= k)
    (h : weakDominates2 a1 a2 b1 b2) :
    weakDominates2 (k * a1) (k * a2) (k * b1) (k * b2) :=
  ⟨Int.mul_le_mul_of_nonneg_left h.1 hk, Int.mul_le_mul_of_nonneg_left h.2 hk⟩

theorem pareto_sum_dominates {a1 a2 b1 b2 : Int} (h : weakDominates2 a1 a2 b1 b2) :
    b1 + b2 <= a1 + a2 :=
  Int.add_le_add h.1 h.2

theorem constraintSlack_feasible {cVal cMin : Int} (h : cMin <= cVal) :
    0 <= constraintSlack cVal cMin := Int.sub_nonneg.mpr h

theorem constraintSlack_monotone {c1 c2 cMin : Int} (h : c1 <= c2) :
    constraintSlack c1 cMin <= constraintSlack c2 cMin :=
  Int.sub_le_sub_right h cMin

theorem noise_nugget_diag_pos {kii tauSq : Int} (hk : 0 <= kii) (ht : 0 < tauSq) :
    0 < kii + tauSq := by
  have h1 := Int.add_lt_add_of_le_of_lt hk ht
  rw [Int.zero_add] at h1
  exact h1

theorem decoupled_cond_count_pos {tCond : Nat} (h : 1 <= tCond) : 0 < tCond := h

theorem acquisition_step_advance (n : Nat) : n < n + 1 := Nat.lt_succ_self n

theorem design_dim_product_pos {d k : Nat} (hd : 1 <= d) (hk : 1 <= k) :
    1 <= d * k := Nat.mul_le_mul hd hk

theorem equality_constraint_residual_zero (cVal : Int) : cVal - cVal = 0 :=
  Int.sub_self cVal

theorem schur_complement_sq_nonneg (z : Int) : 0 <= z * z := by
  cases Int.le_total 0 z with
  | inl hp => exact Int.mul_nonneg hp hp
  | inr hn =>
    have h0 : 0 <= -z := Int.neg_nonneg.mpr hn
    rw [← Int.neg_mul_neg]
    exact Int.mul_nonneg h0 h0

theorem objective_envelope_margin_nonneg {f hi : Int} (h : f <= hi) : 0 <= hi - f :=
  Int.sub_nonneg.mpr h

theorem operating_condition_assoc (c1 c2 c3 : Int) : c1 + c2 + c3 = c1 + (c2 + c3) :=
  Int.add_assoc c1 c2 c3

end MultiobjectiveGpParetoDesign
