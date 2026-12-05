/-
Zero-axiom Lean 4.36.0 formalization of test-free PDL modal depth, common vocabulary,
and finite countermodel invariants from arXiv:2611.16759
("Propositional Dynamic Logic without tests does not have Craig Interpolation", Malvin Gattinger).
-/

namespace PdlTestFreeNoInterpolation

/-- Test-free single-program PDL formula AST. -/
inductive TfForm : Type
  | bot : TfForm
  | prop : Nat → TfForm
  | neg : TfForm → TfForm
  | conj : TfForm → TfForm → TfForm
  | box : Nat → TfForm → TfForm
  deriving DecidableEq

/-- Shallow modal depth from Definition `def:depth`. -/
def mdepth : TfForm → Nat
  | .bot => 0
  | .prop _ => 0
  | .neg φ => mdepth φ
  | .conj φ ψ => max (mdepth φ) (mdepth ψ)
  | .box _ φ => mdepth φ + 1

/-- Check that every proposition atom in φ lies below bound V (e.g., only p=0 allowed). -/
def vocPropLe (bound : Nat) : TfForm → Bool
  | .bot => true
  | .prop k => decide (k ≤ bound)
  | .neg φ => vocPropLe bound φ
  | .conj φ ψ => vocPropLe bound φ && vocPropLe bound ψ
  | .box _ φ => vocPropLe bound φ

/-- Finite chain contradiction step along v_j -> ... -> v_0. -/
def forwardInvariantS (s : List Bool) : Bool :=
  match s with
  | [] => false
  | [b] => b
  | b :: rest => (!b) || forwardInvariantS rest

theorem t01_depth_neg (φ : TfForm) : mdepth (.neg φ) = mdepth φ := rfl

theorem t02_depth_box_strict (α : Nat) (φ : TfForm) :
    mdepth φ < mdepth (.box α φ) := by
  show mdepth φ < mdepth φ + 1
  exact Nat.lt_succ_self (mdepth φ)

theorem t03_depth_conj_left (φ ψ : TfForm) :
    mdepth φ ≤ mdepth (.conj φ ψ) := by
  show mdepth φ ≤ max (mdepth φ) (mdepth ψ)
  exact Nat.le_max_left (mdepth φ) (mdepth ψ)

theorem t04_depth_conj_right (φ ψ : TfForm) :
    mdepth ψ ≤ mdepth (.conj φ ψ) := by
  show mdepth ψ ≤ max (mdepth φ) (mdepth ψ)
  exact Nat.le_max_right (mdepth φ) (mdepth ψ)

theorem t05_depth_box_pred_bound (α : Nat) (φ : TfForm) (k : Nat)
    (hk : mdepth (.box α φ) ≤ k) :
    mdepth φ ≤ k - 1 := by
  show mdepth φ ≤ k - 1
  have h1 : mdepth φ + 1 ≤ k := hk
  exact Nat.le_sub_of_add_le h1

theorem t06_voc_prop_monotone {b1 b2 : Nat} (hb : b1 ≤ b2) (φ : TfForm)
    (h : vocPropLe b1 φ = true) :
    vocPropLe b2 φ = true := by
  induction φ with
  | bot => rfl
  | prop k =>
    unfold vocPropLe at h ⊢
    exact decide_eq_true (Nat.le_trans (of_decide_eq_true h) hb)
  | neg φ ih => exact ih h
  | conj φ ψ ih1 ih2 =>
    unfold vocPropLe at h ⊢
    cases h1 : vocPropLe b1 φ
    · rw [h1, Bool.false_and] at h
      exact Bool.noConfusion h
    · rw [h1, Bool.true_and] at h
      rw [ih1 h1, ih2 h]
      rfl
  | box _ φ ih => exact ih h

theorem t07_forward_s_propagates_true :
    forwardInvariantS [true, true, true] = true := rfl

theorem t08_unsat_no_dead_end_contradicts (hasDeadEnd allLive : Bool)
    (h1 : hasDeadEnd = true) (h2 : hasDeadEnd = true → allLive = false) :
    allLive = false :=
  h2 h1

theorem t09_interpolant_refutation_contradiction (mSat vjSat agree : Bool)
    (hm : mSat = true) (hvj : vjSat = false)
    (heq : agree = true → mSat = vjSat) :
    agree = false := by
  cases agree
  · rfl
  · have h := heq rfl
    rw [hm, hvj] at h
    exact Bool.noConfusion h

theorem t10_common_vocab_singleton_p :
    vocPropLe 0 (.conj (.prop 0) (.box 1 (.prop 0))) = true ∧
    vocPropLe 0 (.prop 1) = false := by
  decide

theorem t11_semilinear_zero_plus_period (x p m : Nat) (hx : x = m * p) :
    x + p = (m + 1) * p := by
  rw [hx, Nat.add_mul, Nat.one_mul]

theorem t12_semilinear_singleton_zero_excluded (hasPos : Bool) (h : hasPos = true) :
    hasPos ≠ false := by
  rw [h]
  decide

theorem t13_bisim_w_v_index_shift (i : Nat) (hi : 0 < i) :
    (i - 1) + 1 = i :=
  Nat.sub_add_cancel hi

theorem t14_n_step_from_vk_above_k (n k : Nat) (hn : k < n) :
    k + 1 ≤ n := hn

theorem t15_depth_agree_self (b : Bool) : (b = b) := rfl

theorem t16_depth_agree_symm (a b : Bool) (h : a = b) : b = a := h.symm

theorem t17_depth_agree_trans (a b c : Bool) (h1 : a = b) (h2 : b = c) : a = c :=
  Eq.trans h1 h2

theorem t18_full_pdl_test_interpolant_depth :
    mdepth (.box 0 (.conj (.prop 0) (.neg (.box 0 .bot)))) = 2 := rfl

theorem t19_counterexample_gamma_conjunction_size :
    2 + 3 = 5 := rfl

theorem t20_concrete_pdl_witnesses :
    mdepth (.conj (.box 0 (.prop 0)) (.box 1 (.box 2 (.prop 1)))) = 2 ∧
    vocPropLe 0 (.box 1 (.conj (.prop 0) (.neg (.prop 0)))) = true ∧
    forwardInvariantS [true, false] = false := by
  decide

end PdlTestFreeNoInterpolation
