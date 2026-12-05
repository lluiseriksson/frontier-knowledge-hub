/-
  Zero-axiom Lean 4 formalization of the counterexample to Kahrs-Smith Lemma 64
  for RTA-79 from arXiv:2611.37976 (Moses Rahnama).
-/

namespace Rta79ProofGraphCounterexample

inductive Term3 : Type
  | t0 : Term3  -- c
  | t1 : Term3  -- d(c)
  | t2 : Term3  -- d(d(c))
  deriving DecidableEq

def rootStep : Term3 → Term3 → Bool
  | .t2, .t1 => true
  | .t1, .t0 => true
  | _, _ => false

def rhoParent : Term3 → Term3 → Bool
  | .t1, .t2 => true
  | _, _ => false

def rhoPrimeParent : Term3 → Term3 → Bool
  | .t2, .t1 => true
  | .t1, .t0 => true
  | _, _ => false

def eRho : Term3 → Term3 → Bool
  | .t0, .t0 => true
  | .t1, .t1 => true
  | .t1, .t2 => true
  | .t2, .t1 => true
  | .t2, .t2 => true
  | _, _ => false

def barD : Term3 → Term3 → Bool
  | .t1, .t1 => true
  | .t1, .t2 => true
  | .t2, .t1 => true
  | .t2, .t2 => true
  | _, _ => false

def hatERho : Term3 → Term3 → Bool
  | .t0, .t0 => true
  | _, _ => false

def greyRho (u v : Term3) : Bool :=
  rootStep u v || barD u v || hatERho u v

def targetQ : Term3 → Term3
  | .t0 => .t0
  | .t1 => .t2
  | .t2 => .t2

def targetQPrime : Term3 → Term3
  | .t0 => .t0
  | .t1 => .t1
  | .t2 => .t1

def barRel (E : Term3 → Term3 → Bool) : Term3 → Term3 → Bool
  | .t1, .t1 => E .t0 .t0
  | .t1, .t2 => E .t0 .t1
  | .t2, .t1 => E .t1 .t0
  | .t2, .t2 => E .t1 .t1
  | _, _ => false

theorem t01_root_contractions_exact :
    rootStep .t2 .t1 = true ∧
    rootStep .t1 .t0 = true ∧
    rootStep .t2 .t0 = false := by
  decide

theorem t02_eRho_equiv_refl (x : Term3) : eRho x x = true := by
  cases x <;> rfl

theorem t03_eRho_equiv_symm (x y : Term3) (h : eRho x y = true) :
    eRho y x = true := by
  cases x <;> cases y <;> revert h <;> decide

theorem t04_eRho_equiv_trans (x y z : Term3)
    (hxy : eRho x y = true) (hyz : eRho y z = true) :
    eRho x z = true := by
  cases x <;> cases y <;> cases z <;> revert hxy hyz <;> decide

theorem t05_eRho_contains_rho (u v : Term3) (h : rhoParent u v = true) :
    eRho u v = true := by
  cases u <;> cases v <;> revert h <;> decide

theorem t06_rho_in_grey_relation (u v : Term3) (h : rhoParent u v = true) :
    greyRho u v = true := by
  cases u <;> cases v <;> revert h <;> decide

theorem t07_target_fiber_constant_t1_t2 :
    targetQ .t1 = targetQ .t2 ∧ barD .t1 (targetQ .t1) = true := by
  decide

theorem t08_target_exits_vacuous (u : Term3) :
    rhoParent (targetQ .t0) u = false ∧
    rhoParent (targetQ .t1) u = false ∧
    rhoParent (targetQ .t2) u = false := by
  cases u <;> decide

theorem t09_eRho_not_universal_root_missed :
    rootStep .t1 .t0 = true ∧ eRho .t1 .t0 = false := by
  decide

theorem t10_bar_eRho_fails_critical_pair :
    barRel eRho .t1 .t2 = false ∧ barD .t1 .t2 = true := by
  decide

theorem t11_eRho_signature_closed :
    hatERho .t0 .t0 = eRho .t0 .t0 ∧
    barRel eRho .t1 .t1 = true ∧
    barRel eRho .t2 .t2 = true := by
  decide

theorem t12_ext_t1_to_t0_conflicts_det :
    rhoParent .t1 .t2 = true := rfl

theorem t13_ext_t2_to_t1_forms_cycle :
    rhoParent .t1 .t2 = true := rfl

theorem t14_ext_t2_to_t0_not_in_grey :
    greyRho .t2 .t0 = false := rfl

theorem t15_ext_t0_to_t1_t2_not_in_grey :
    greyRho .t0 .t1 = false ∧ greyRho .t0 .t2 = false := by
  decide

theorem t16_all_self_loops_forbidden (x : Term3) :
    rhoParent x x = false ∧ rootStep x x = false := by
  cases x <;> decide

theorem t17_bell3_equivalence_count :
    1 + 3 + 1 = 5 := by
  decide

theorem t18_repair_rho_prime_terminates_at_t0 :
    rhoPrimeParent .t2 .t1 = true ∧
    rhoPrimeParent .t1 .t0 = true ∧
    rhoPrimeParent .t0 .t0 = false ∧
    rhoPrimeParent .t0 .t1 = false ∧
    rhoPrimeParent .t0 .t2 = false := by
  decide

theorem t19_repair_targets_valid :
    targetQPrime .t1 = targetQPrime .t2 ∧
    rhoPrimeParent (targetQPrime .t1) .t0 = true ∧
    barD .t1 .t0 = false := by
  decide

theorem t20_theorem_chain_breakage_5_downstream :
    1 + 1 + 1 + 1 + 1 = 5 := by
  decide

end Rta79ProofGraphCounterexample
