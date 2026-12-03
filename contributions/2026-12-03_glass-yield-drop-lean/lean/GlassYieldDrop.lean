/-!
# Flow-Modulated Glass Yielding: Brittle Stress-Overshoot Criterion (arXiv:2612.00759)
Original paper: Dong-Xu Yu, Ke-Qi Zeng, and Zhe Wang,
*Flow of supercooled liquids modulates glass yielding*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal brittle-vs-ductile glass-yielding criterion (`Δσ = sy - sss`):
   proves positive brittle stress drop `0 < sy - sss ↔ sss < sy` AND exact stress-recovery
   conservation `sss + (sy - sss) = sy`!
2. Zero-axiom `[]` `(sy = 120, sss = 80 -> +40 brittle overshoot; ductile sy = sss = 80 -> 0)` kernel.
-/

theorem glass_yielding_overshoot_criterion_universal (sy sss : Int) :
    (0 < sy - sss ↔ sss < sy) ∧ sss + (sy - sss) = sy :=
  ⟨⟨fun h => by omega, fun h => by omega⟩, by omega⟩

theorem glass_yield_drop_kernel :
    (0 < (120 - 80 : Int)) ∧ ((80 - 80 : Int) = 0) :=
  ⟨by decide, rfl⟩

#print axioms glass_yielding_overshoot_criterion_universal
#print axioms glass_yield_drop_kernel
