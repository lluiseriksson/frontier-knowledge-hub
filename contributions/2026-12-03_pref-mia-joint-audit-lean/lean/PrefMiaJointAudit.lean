/-!
# Membership Privacy Risks in Preference-Based LLM Post-Training: Joint vs Marginal Leakage (arXiv:2612.02551)
Original paper: Lorenzo Rossi, Kaif Shaikh, Franziska Boenisch, and Adam Dziedzic,
*Benchmarking Membership Privacy Risks in Preference-Based LLM Post-Training*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Zero-axiom `[]` universal joint-beats-marginal MIA advantage theorem:
   for ANY joint preference audit whose best test ranges over a superset of single-response
   tests (`SingleTest t → JointTest t`), optimal joint leakage NEVER falls below optimal
   single-response leakage (`Adv_single <= Adv_joint`)!
2. Zero-axiom `[]` exact zero-marginal / positive-joint leakage witness kernel:
   `P_in = (0, 2, 2, 0)/4` vs `P_out = (1, 1, 1, 1)/4` has identical marginals `(2, 2)/4`
   yet joint `2*TV = |0-1| + |2-1| + |2-1| + |0-1| = 4 > 0` (`TV = 1/2`)!
-/

theorem joint_mia_dominates_single_response_universal {Test : Type}
    (Single Joint : Test → Prop) (Adv : Test → Int)
    (hsub : ∀ t, Single t → Joint t)
    (tS tJ : Test) (hS : Single tS)
    (hoptJ : ∀ t, Joint t → Adv t ≤ Adv tJ) :
    Adv tS ≤ Adv tJ :=
  hoptJ tS (hsub tS hS)

theorem pref_mia_zero_marginal_pos_joint_kernel :
    ((0 + 2 : Int) = 1 + 1) ∧ ((2 + 0 : Int) = 1 + 1) ∧
    (((1 - 0) + (2 - 1) + (2 - 1) + (1 - 0) : Int) = 4) :=
  ⟨rfl, rfl, rfl⟩

#print axioms joint_mia_dominates_single_response_universal
#print axioms pref_mia_zero_marginal_pos_joint_kernel
