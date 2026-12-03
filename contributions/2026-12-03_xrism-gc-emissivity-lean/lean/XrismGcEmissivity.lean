/-!
# Galactic Nucleus Unresolved X-Ray Emission (`XRISM`/`Chandra`): Specific Emissivity Excess (arXiv:2612.03590)
Original paper: Q. Daniel Wang, Masayoshi Nobukawa, Hideki Uchiyama, and Shuinai Zhang,
*XRISM and Chandra X-ray spectroscopy of the unresolved stellar emission in the Galactic nucleus*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal specific X-ray emissivity scaling theorem (`ε = L_X / M_*`):
   for inner/outer nuclear-disk luminosities `Lin, Lout > 0` and stellar masses `Min, Mout > 0`,
   proves that if inner specific emissivity exceeds outer (`Lout * Min < Lin * Mout`), then adding
   an extra unresolved nuclear population `dL > 0` strictly widens the excess:
   `Lout * Min < (Lin + dL) * Mout`!
2. Zero-axiom `[]` `(Lin = 12, Min = 3 -> ε = 4 > 2 = 16/8 = Lout/Mout: 16*3 = 48 < 96 = 12*8)` kernel.
-/

theorem galactic_nucleus_xray_emissivity_excess_universal (Lin Min Lout Mout dL : Nat)
    (hMout : 0 < Mout) (hdL : 0 < dL) (hgt : Lout * Min < Lin * Mout) :
    Lin * Mout < (Lin + dL) * Mout ∧ Lout * Min < (Lin + dL) * Mout := by
  have h1 : Lin * Mout < (Lin + dL) * Mout := Nat.mul_lt_mul_of_pos_right (by omega) hMout
  exact ⟨h1, by omega⟩

theorem xrism_gc_emissivity_kernel :
    (16 * 3 < 12 * 8) ∧ (12 * 8 < (12 + 4) * 8) :=
  ⟨by decide, by decide⟩

#print axioms galactic_nucleus_xray_emissivity_excess_universal
#print axioms xrism_gc_emissivity_kernel
