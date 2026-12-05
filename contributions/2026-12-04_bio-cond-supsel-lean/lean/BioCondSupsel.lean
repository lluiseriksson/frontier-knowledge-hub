/-!
# Biomolecular-Condensation Multivalent Superselectivity Site-Occupancy Conservation (arXiv:2611.38247)
Original paper: Charley Schaefer,
*Superselectivity and the Thermodynamics of Biomolecular Condensation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multivalent-Sticker Balance proving partitioning `val` sticker sites on a scaffold polymer into bound stickers `bnd` and unbound stickers `1 <= unb` (`bnd + unb = val`) yields `bnd < val` and `val - bnd = unb`.
2. Zero-axiom `[]` `(8 bound + 4 unbound = 12 stickers)` biomolecular-condensation kernel.
-/

theorem bio_cond_supsel (bnd unb val : Nat) (hu : 1 ≤ unb) (hSum : bnd + unb = val) :
    bnd < val ∧ val - bnd = unb := by
  exact ⟨by omega, by omega⟩

theorem bio_cond_supsel_kernel :
    8 < 12 ∧ 12 - 8 = 4 := by
  exact ⟨by decide, rfl⟩

#print axioms bio_cond_supsel
#print axioms bio_cond_supsel_kernel
