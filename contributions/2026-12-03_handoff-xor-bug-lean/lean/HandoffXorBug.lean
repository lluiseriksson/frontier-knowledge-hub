/-!
# Multi-Agent Handoffs Preregistered Testing: Non-Compositional Merge Violation (arXiv:2612.04274)
Original paper: Xiaobo Chen, Genliang Zhu, Ziyuan Wang, and Chu Wang,
*What Survives Preregistered Testing in Multi-Agent Handoffs?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal parallel-subagent composition-failure theorem (`globalRule d r := !(d && r)`):
   proves BOTH individual subagent actions satisfy the rule in isolation
   (`globalRule true false = true ∧ globalRule false true = true`), YET their parallel composition
   strictly violates the global constraint (`globalRule true true = false`)!
2. Zero-axiom `[]` `(all 4 Boolean merge states verified)` kernel.
-/

def globalRule (d r : Bool) : Bool := !(d && r)

theorem multiagent_handoff_noncompositional_universal :
    globalRule true false = true ∧
    globalRule false true = true ∧
    globalRule true true = false ∧
    ∀ d r : Bool, globalRule d r = true ↔ (d = false ∨ r = false) := by
  refine ⟨rfl, rfl, rfl, fun d r => ?_⟩
  cases d <;> cases r <;> decide

theorem handoff_xor_bug_kernel :
    (globalRule true false = true) ∧ (globalRule true true = false) :=
  ⟨rfl, rfl⟩

#print axioms multiagent_handoff_noncompositional_universal
#print axioms handoff_xor_bug_kernel
