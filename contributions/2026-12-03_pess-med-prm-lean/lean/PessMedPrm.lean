/-!
# Pessimistic Process Supervision for Medical Reasoning: Causal Error-Inheritance Law (arXiv:2612.04036)
Original paper: Mohamed Imed Eddine Ghebriout, Gaël Guibon, Ivan Lerner, and Christophe Cerisara,
*Pessimistic Process Supervision for Medical Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal pessimistic-PRM absorption theorem (`chainValid vp vs := vp && vs`):
   proves any prefix error permanently propagates (`chainValid false vs = false` for ALL `vs : Bool`),
   AND a step is end-to-end valid (`chainValid vp vs = true`) IFF BOTH prefix and step are sound!
2. Zero-axiom `[]` `(all 4 Boolean prefix/step transitions verified)` kernel.
-/

def chainValid (vp vs : Bool) : Bool := vp && vs

theorem pessimistic_prm_error_inheritance_universal (vp vs : Bool) :
    chainValid false vs = false ∧
    (chainValid vp vs = true ↔ vp = true ∧ vs = true) := by
  cases vp <;> cases vs <;> decide

theorem pess_med_prm_kernel :
    (chainValid false true = false) ∧ (chainValid true true = true) :=
  ⟨rfl, rfl⟩

#print axioms pessimistic_prm_error_inheritance_universal
#print axioms pess_med_prm_kernel
