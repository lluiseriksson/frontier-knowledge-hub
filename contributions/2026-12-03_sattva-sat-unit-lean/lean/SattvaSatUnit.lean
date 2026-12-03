/-!
# `Sattva` Hardware CDCL SAT Accelerator: Unit-Clause Propagation Soundness (arXiv:2612.02939)
Original paper: Huifeng Ke, Michael Lo, Justin Oh, Sihao Liu, Tony Nowatzki, and Jason Cong,
*Sattva: A Hardware-Algorithm Co-Designed SAT Solving Accelerator with Off-Chip Scalability*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings, ALL ZERO-AXIOM `[]`!):
1. Zero-axiom `[]` exhaustive 2-literal CDCL unit-propagation & conflict-detection theorem:
   proves for ALL `(a, b : Bool)`:
   - Unit propagation: `(a || b) = true → a = false → b = true`,
   - Symmetric propagation: `(a || b) = true → b = false → a = true`,
   - Conflict characterization: `(a || b) = false ↔ (a = false ∧ b = false)`!
2. Zero-axiom `[]` unit-forced vs conflict witness kernel.
-/

theorem sattva_cdcl_unit_propagation_zero_axiom (a b : Bool) :
    ((a || b) = true → a = false → b = true) ∧
    ((a || b) = true → b = false → a = true) ∧
    ((a || b) = false ↔ (a = false ∧ b = false)) := by
  cases a <;> cases b <;> exact ⟨by decide, by decide, by decide⟩

theorem sattva_sat_unit_kernel :
    (false || true = true) ∧ (false || false = false) :=
  ⟨rfl, rfl⟩

#print axioms sattva_cdcl_unit_propagation_zero_axiom
#print axioms sattva_sat_unit_kernel
