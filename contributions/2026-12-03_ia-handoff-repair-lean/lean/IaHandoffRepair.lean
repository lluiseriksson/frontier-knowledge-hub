/-!
# Inter-Stage Handoff Repair in LLM Intention Analysis (arXiv:2612.01915)
Original paper: Xiaodong Li, Mingyuan Ma, Zheyu Zhang,
*Closing the Stage Boundary: Inter-Stage Handoff Repair Reduces Over-Refusal in LLM Intention Analysis*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-stage Intention Analysis over-refusal reduction theorem:
   for positive Stage-1 benign pass rate `p1 > 0` (out of `D`) and Stage-2 handoff repair
   improving benign compliance `p2Old < p2New` (`<= D`), proves end-to-end over-refusal
   `D * D - p1 * p2New < D * D - p1 * p2Old` strictly decreases by exact `p1 * (p2New - p2Old)`!
2. Zero-axiom `[]` `(D=100, p1=90, p2: 70 -> 95 cuts over-refusal from 37% to 14.5%)` kernel.
-/

theorem ia_handoff_over_refusal_drop_universal (D p1 p2Old p2New : Int)
    (hp1 : 0 < p1) (himp : p2Old < p2New) :
    (D * D - p1 * p2Old) - (D * D - p1 * p2New) = p1 * (p2New - p2Old) ∧
    D * D - p1 * p2New < D * D - p1 * p2Old := by
  have hid : (D * D - p1 * p2Old) - (D * D - p1 * p2New) = p1 * (p2New - p2Old) := by
    rw [Int.mul_sub]
    omega
  have hpos : 0 < p1 * (p2New - p2Old) := Int.mul_pos hp1 (by omega)
  exact ⟨hid, by omega⟩

theorem ia_handoff_repair_kernel :
    ((100 * 100 - 90 * 95 : Int) = 1450) ∧ ((100 * 100 - 90 * 70 : Int) = 3700) ∧
    ((1450 : Int) < 3700) :=
  ⟨rfl, rfl, by decide⟩

#print axioms ia_handoff_over_refusal_drop_universal
#print axioms ia_handoff_repair_kernel
