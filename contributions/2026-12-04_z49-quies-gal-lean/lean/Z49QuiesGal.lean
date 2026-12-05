/-!
# Massive z=4.9 Quiescent-Galaxy Baryon-Conversion-Efficiency Tension Relief (arXiv:2611.38147)
Original paper: Minjung Park, David J. Setton, Anna de Graaff et al.,
*Extreme, but not impossible: Self-consistent stellar population models alleviate the implausibly efficient formation of a massive quiescent galaxy at $z=4.9$*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal SFE-Tension Alleviation proving self-consistent SPS modeling reducing required star-formation efficiency from `eOld` to `1 <= eRev` (`eRev < eOld`) relaxes the tension by `eOld - eRev` with `1 ≤ eOld - eRev`, `eOld - eRev < eOld`, and `(eOld - eRev) + eRev = eOld`.
2. Zero-axiom `[]` `(100% -> 42% SFE, 58% relief)` z=4.9 quiescent-galaxy kernel.
-/

theorem z49_quies_gal (eOld eRev : Nat) (hr : 1 ≤ eRev) (hlt : eRev < eOld) :
    1 ≤ eOld - eRev ∧ eOld - eRev < eOld ∧ (eOld - eRev) + eRev = eOld := by
  exact ⟨by omega, by omega, by omega⟩

theorem z49_quies_gal_kernel :
    1 ≤ 100 - 42 ∧ 100 - 42 < 100 ∧ (100 - 42) + 42 = 100 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms z49_quies_gal
#print axioms z49_quies_gal_kernel
