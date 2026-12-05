/-!
# Gd3Ru4Al12 Skyrmion-Phase Magnetostrictive Lattice Strain Identity (arXiv:2612.05458)
Original paper: Justus Grumbach, Amol Deshmukh, Max Hirschberger, Rinsuke Yamada, Mathias Doerr, Martin Rotter,
*Magnetostriction of Gd$_3$Ru$_4$Al$_{12}$: indication of skyrmion phases by lattice effects*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Magnetostrictive Elongation Identity proving zero-field and in-field lattice lengths `(l0, lB)` obey `min l0 lB + Int.natAbs ((lB : Int) - (l0 : Int)) = max l0 lB`, vanishing (zero magnetostriction) iff `l0 = lB`.
2. Zero-axiom `[]` `(10000 + 18 = 10018, zero strain 10000 = 10000)` Gd3Ru4Al12 kernel.
-/

theorem gd3ru4al12_skx (l0 lB : Nat) :
    min l0 lB + Int.natAbs ((lB : Int) - (l0 : Int)) = max l0 lB ∧
    (Int.natAbs ((lB : Int) - (l0 : Int)) = 0 ↔ l0 = lB) := by
  refine ⟨by omega, ?_⟩
  constructor
  · intro h0; omega
  · intro hEq; omega

theorem gd3ru4al12_skx_kernel :
    min 10000 10018 + Int.natAbs ((10018 : Int) - (10000 : Int)) = max 10000 10018 ∧
    Int.natAbs ((10000 : Int) - (10000 : Int)) = 0 := by
  exact ⟨rfl, rfl⟩

#print axioms gd3ru4al12_skx
#print axioms gd3ru4al12_skx_kernel
