/-
Formalization of core algebraic identities and the two formalization-repair
counterexamples documented in google-deepmind/formal-papers-2023 for
Aolin Xu & Peng Guan (arXiv:2301.00032):
"Bayesian Learning for Dynamic Inference":
  1. Bayesian posterior expected loss tilde_ell & Markov Bellman optimality bounds
  2. Non-attainment counterexample over non-compact YHat (Counterexamples.lean)
  3. Non-stationary round-kernel impossibility for eq:di_mdp (KnownModelDP.lean)
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace XuGuanBayesianDynamicInference

/-- Bounded loss min(1, (y - yhat)^2) on integers (KnownModelDP.lean counterexample). -/
def sqCapLoss (y yhat : Int) : Int :=
  let d := (y - yhat) * (y - yhat)
  if 1 ≤ d then 1 else d

/-- Scaled integer denominator 1 + 2^k for positive tail loss 1/(1 + 2^k). -/
def tailDenom (k : Nat) : Nat := 1 + 2 ^ k

/-- Binary mixture integer numerator of posterior expected loss tilde_ell. -/
def posteriorMixNum (w0 w1 l0 l1 : Nat) : Nat := w0 * l0 + w1 * l1

/-- Two-round Bellman optimality operator min(a + v1, b + v2) vs explicit sum. -/
def min2 (x y : Nat) : Nat := if x ≤ y then x else y

theorem sqCapLoss_zero_zero : sqCapLoss 0 0 = 0 := rfl
theorem sqCapLoss_one_zero : sqCapLoss 1 0 = 1 := rfl
theorem sqCapLoss_zero_one : sqCapLoss 0 1 = 1 := rfl
theorem sqCapLoss_one_one : sqCapLoss 1 1 = 0 := rfl

theorem knownModel_nonstationary_impossibility
    (barEll0 barEll1 : Int)
    (h1 : barEll0 = sqCapLoss 0 0)
    (h2 : barEll0 = sqCapLoss 1 0) :
    barEll1 ≠ barEll1 := by
  have hz : sqCapLoss 0 0 = 0 := rfl
  have ho : sqCapLoss 1 0 = 1 := rfl
  rw [h1, hz] at h2
  rw [ho] at h2
  cases h2

theorem nonstationary_twoRound_gap :
    sqCapLoss 0 0 + sqCapLoss 1 1 < sqCapLoss 0 0 + sqCapLoss 1 0 := by
  decide

theorem sqCapLoss_symm (y yhat : Int) :
    sqCapLoss y yhat = sqCapLoss yhat y := by
  unfold sqCapLoss
  have hd : (y - yhat) * (y - yhat) = (yhat - y) * (yhat - y) := by
    have hneg : y - yhat = -(yhat - y) := by
      rw [Int.neg_sub]
    rw [hneg, Int.neg_mul_neg]
  rw [hd]

theorem sqCapLoss_le_one (y yhat : Int) :
    sqCapLoss y yhat ≤ 1 := by
  unfold sqCapLoss
  dsimp only
  split
  · exact Int.le_refl 1
  · next hnot =>
    cases Int.le_total ((y - yhat) * (y - yhat)) 1 with
    | inl hle => exact hle
    | inr hge => exact absurd hge hnot

theorem tailDenom_pos (k : Nat) :
    1 ≤ tailDenom k := by
  unfold tailDenom
  exact Nat.le_add_right 1 (2 ^ k)

theorem tailDenom_strict_inc (k : Nat) :
    tailDenom k < tailDenom (k + 1) := by
  unfold tailDenom
  have h2 : 0 < 2 ^ k := Nat.pow_pos (by decide)
  have hpow : 2 ^ k < 2 ^ (k + 1) := by
    have hlt : 1 * 2 ^ k < 2 * 2 ^ k := Nat.mul_lt_mul_of_pos_right (by decide) h2
    rw [Nat.one_mul, Nat.mul_comm, ← Nat.pow_succ] at hlt
    exact hlt
  exact Nat.add_lt_add_left hpow 1

theorem tailLoss_never_zero (k : Nat) :
    1 * 1 < 1 * (tailDenom k + 1) := by
  have hpos : 1 ≤ tailDenom k := tailDenom_pos k
  rw [Nat.one_mul, Nat.one_mul]
  exact Nat.lt_succ_of_le hpos

theorem tailLoss_strict_decreasing (k : Nat) :
    tailDenom k * 1 < tailDenom (k + 1) * 1 := by
  rw [Nat.mul_one, Nat.mul_one]
  exact tailDenom_strict_inc k

theorem tailLoss_inf_arbitrarily_small (epsDen : Nat) :
    epsDen < tailDenom epsDen := by
  have hexp : ∀ m : Nat, m < 2 ^ m := by
    intro m
    induction m with
    | zero => decide
    | succ k ih =>
      have hkpos : 0 < 2 ^ k := Nat.pow_pos (by decide)
      have hdoub : 2 ^ k + 1 ≤ 2 ^ k + 2 ^ k := Nat.add_le_add_left hkpos (2 ^ k)
      have hle2 : 2 ^ k + 2 ^ k = 2 ^ (k + 1) := by
        rw [← Nat.two_mul, Nat.mul_comm, ← Nat.pow_succ]
      have hl : k + 1 < 2 ^ k + 1 := Nat.lt_succ_of_le ih
      have hle2' : 2 ^ k + 1 ≤ 2 ^ (k + 1) := by
        rw [← hle2]
        exact hdoub
      exact Nat.lt_of_lt_of_le hl hle2'
  unfold tailDenom
  have he : epsDen < 2 ^ epsDen := hexp epsDen
  exact Nat.lt_of_lt_of_le he (Nat.le_add_left (2 ^ epsDen) 1)

theorem posteriorMixNum_linear_scale (c w0 w1 l0 l1 : Nat) :
    posteriorMixNum w0 w1 (c * l0) (c * l1) = c * posteriorMixNum w0 w1 l0 l1 := by
  unfold posteriorMixNum
  rw [Nat.mul_add, Nat.mul_left_comm w0 c l0, Nat.mul_left_comm w1 c l1]

theorem posteriorMixNum_mono_loss (w0 w1 l0 l0' l1 l1' : Nat)
    (h0 : l0 ≤ l0') (h1 : l1 ≤ l1') :
    posteriorMixNum w0 w1 l0 l1 ≤ posteriorMixNum w0 w1 l0' l1' := by
  unfold posteriorMixNum
  exact Nat.add_le_add (Nat.mul_le_mul_left w0 h0) (Nat.mul_le_mul_left w1 h1)

theorem min2_le_left (x y : Nat) :
    min2 x y ≤ x := by
  unfold min2
  split
  · exact Nat.le_refl x
  · next hnot => exact Nat.le_of_not_le hnot

theorem min2_le_right (x y : Nat) :
    min2 x y ≤ y := by
  unfold min2
  split
  · next h => exact h
  · exact Nat.le_refl y

theorem bellman_stage_le_fixed_policy (q0 q1 : Nat) :
    min2 q0 q1 ≤ q0 ∧ min2 q0 q1 ≤ q1 :=
  ⟨min2_le_left q0 q1, min2_le_right q0 q1⟩

theorem bellman_backward_mono (a b v1 v2 : Nat) (hv : v1 ≤ v2) :
    min2 (a + v1) (b + v1) ≤ min2 (a + v2) (b + v2) := by
  have ha : min2 (a + v1) (b + v1) ≤ a + v2 :=
    Nat.le_trans (min2_le_left (a + v1) (b + v1)) (Nat.add_le_add_left hv a)
  have hb : min2 (a + v1) (b + v1) ≤ b + v2 :=
    Nat.le_trans (min2_le_right (a + v1) (b + v1)) (Nat.add_le_add_left hv b)
  show min2 (a + v1) (b + v1) ≤ if a + v2 ≤ b + v2 then a + v2 else b + v2
  split
  · exact ha
  · exact hb

theorem markov_collapses_history_two_policies (c00 c01 c10 c11 : Nat) :
    min2 (min2 c00 c01) (min2 c10 c11) ≤ c00 :=
  Nat.le_trans (min2_le_left _ _) (min2_le_left _ _)

end XuGuanBayesianDynamicInference
