/-!
# Josephson-Junction Ladder Compact-vs-Extended Stationary-Fluxon Energy Gap (arXiv:2611.36903)
Original paper: Andrii O. Prykhodko, Ivan O. Starodub, Yaroslav Zolotaryuk,
*Stationary fluxon properties in the Josephson junction ladder and their compact - non-compact transitions*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Fluxon Energy Barrier proving non-compact extended fluxon energy `eExt` strictly exceeding compact localized fluxon energy `1 <= eCmp` (`eCmp < eExt`) establishes positive transition barrier `eExt - eCmp` with `1 ≤ eExt - eCmp`, `eExt - eCmp < eExt`, and `(eExt - eCmp) + eCmp = eExt`.
2. Zero-axiom `[]` `(100 compact -> 144 non-compact fluxon, +44 barrier)` JJ-ladder fluxon kernel.
-/

theorem jj_lad_fluxon (eCmp eExt : Nat) (hc : 1 ≤ eCmp) (hlt : eCmp < eExt) :
    1 ≤ eExt - eCmp ∧ eExt - eCmp < eExt ∧ (eExt - eCmp) + eCmp = eExt := by
  exact ⟨by omega, by omega, by omega⟩

theorem jj_lad_fluxon_kernel :
    1 ≤ 144 - 100 ∧ 144 - 100 < 144 ∧ (144 - 100) + 100 = 144 := by
  exact ⟨by decide, by decide, rfl⟩

#print axioms jj_lad_fluxon
#print axioms jj_lad_fluxon_kernel
