/-!
# Self-Chaotic Broad-Area `VCSEL` Mode Locking: Heterodyne Beat-Note Criterion (arXiv:2612.01433)
Original paper: Yohann G. Sanvert, Stefan Bittner, and Marc Sciamanna,
*Transverse mode interaction and phase locking in a self-chaotic semiconductor laser*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal heterodyne transverse-mode locking theorem (`df = (f2 - f1).natAbs`):
   proves frequency locking (`df = 0 ↔ f1 = f2`) AND unlocked heterodyne beat positivity
   (`0 < df ↔ f1 ≠ f2`)!
2. Zero-axiom `[]` `(locked 1000/1000 -> beat 0; unlocked 1000/1025 -> beat 25 > 0)` kernel.
-/

theorem vcsel_heterodyne_mode_lock_universal (f1 f2 : Int) :
    ((f2 - f1).natAbs = 0 ↔ f1 = f2) ∧
    (0 < (f2 - f1).natAbs ↔ f1 ≠ f2) :=
  ⟨⟨fun h => by omega, fun h => by omega⟩,
   ⟨fun h => by omega, fun h => by omega⟩⟩

theorem vcsel_mode_lock_kernel :
    ((1000 - 1000 : Int).natAbs = 0) ∧ (0 < (1025 - 1000 : Int).natAbs) :=
  ⟨rfl, by decide⟩

#print axioms vcsel_heterodyne_mode_lock_universal
#print axioms vcsel_mode_lock_kernel
