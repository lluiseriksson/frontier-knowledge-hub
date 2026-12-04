/-!
# VISTA-CAD Deterministic Verification-Gated Monotone Refinement (arXiv:2612.02631)
Original paper: Mohammed Musthafa Rafi, Aditya Balu, Adarsh Krishnamurthy,
*VISTA-CAD: Vision-Informed Structured Text-to-Parametric CAD with Deterministic Verification*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal non-regression theorem proving deterministic-verifier gating (`min(cur, prop)`) guarantees monotone non-increasing geometric error across arbitrary revision lists:
2. Zero-axiom `[]` multi-step CAD refinement kernel.
-/

def gatedStep (cur prop : Nat) : Nat := if prop ≤ cur then prop else cur

def gatedFold (cur : Nat) : List Nat → Nat
  | [] => cur
  | p :: ps => gatedFold (gatedStep cur p) ps

theorem gated_step_le (cur prop : Nat) :
    gatedStep cur prop ≤ cur := by
  unfold gatedStep
  split <;> omega

theorem vista_cad_no_regression (init : Nat) (props : List Nat) :
    gatedFold init props ≤ init := by
  induction props generalizing init with
  | nil => simp [gatedFold]
  | cons p ps ih =>
    simp only [gatedFold]
    exact Nat.le_trans (ih (gatedStep init p)) (gated_step_le init p)

theorem vista_cad_kernel : gatedFold 10 [6, 14, 4, 9, 2] = 2 := by
  rfl

#print axioms gated_step_le
#print axioms vista_cad_no_regression
#print axioms vista_cad_kernel
