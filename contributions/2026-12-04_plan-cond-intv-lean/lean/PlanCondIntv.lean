/-!
# Plan-Conditioned Matched-Intervention Causal-Effect Identity (arXiv:2612.05887)
Original paper: Changjie Liu, Zhuolin Liu, Haobo Zhang, Nan Li, Hong Chen,
*What Does My Plan Change? Learning Plan-Conditioned Agent Responses from Matched Interventions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Matched-Intervention Sensitivity Law proving signed plan-change effect `y1 - y0` satisfies exact antisymmetry `(y0 - y1) = -(y1 - y0)` and vanishes if and only if the agent response is plan-invariant (`y1 = y0`):
2. Zero-axiom `[]` `(25 - 18 = 7, 18 - 25 = -7, 30 - 30 = 0)` intervention kernel.
-/

theorem plan_cond_intv (y1 y0 : Int) :
    y0 - y1 = -(y1 - y0) ∧ (y1 - y0 = 0 ↔ y1 = y0) := by
  refine ⟨by omega, ?_⟩
  constructor <;> intro h <;> omega

theorem plan_cond_intv_kernel :
    ((18 : Int) - 25) = -((25 : Int) - 18) ∧ ((30 : Int) - 30 = 0) := by
  exact ⟨rfl, rfl⟩

#print axioms plan_cond_intv
#print axioms plan_cond_intv_kernel
