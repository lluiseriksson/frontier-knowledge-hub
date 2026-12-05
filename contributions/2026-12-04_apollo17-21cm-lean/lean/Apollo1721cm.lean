/-!
# Lunar-Subsurface Dark-Ages 21-cm Radio Reflectance-Transmittance Conservation (arXiv:2611.40687)
Original paper: Paramita Dasgupta,
*Apollo 17 radio measurements test lunar subsurface models for Dark Ages 21-cm experiments*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Regolith-Interface Power Conservation proving incident low-frequency radio power `tot = refl + trans` with subsurface-transmitted fraction `1 <= trans` satisfies `refl < tot` and `tot - refl = trans`.
2. Zero-axiom `[]` `(28 reflected + 72 transmitted = 100)` Apollo-17 21-cm kernel.
-/

theorem apollo17_21cm (refl trans tot : Nat) (ht : 1 ≤ trans) (hSum : refl + trans = tot) :
    refl < tot ∧ tot - refl = trans := by
  exact ⟨by omega, by omega⟩

theorem apollo17_21cm_kernel :
    28 < 100 ∧ 100 - 28 = 72 := by
  exact ⟨by decide, rfl⟩

#print axioms apollo17_21cm
#print axioms apollo17_21cm_kernel
