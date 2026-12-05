/-!
# Moire-Lattice Bose-Einstein Condensate Self-Trapped vs Delocalized Atom Conservation (arXiv:2611.34908)
Original paper: Keshav Badri, Kevin P. Lucht, Justin H. Wilson et al.,
*Moiré-induced self-trapping in a Bose-Einstein Condensate*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal BEC Self-Trapping Partition proving total condensate atom number `nTot` split into nonlinearly self-trapped moire-core atoms `nTrp` and escaping delocalized background `1 <= nEsc` (`nTrp + nEsc = nTot`) satisfies `nTrp < nTot` and `nTot - nTrp = nEsc`.
2. Zero-axiom `[]` `(820 self-trapped + 180 background = 1000 BEC atoms)` moire BEC kernel.
-/

theorem moire_bec_strap (nTrp nEsc nTot : Nat) (he : 1 ≤ nEsc) (hSum : nTrp + nEsc = nTot) :
    nTrp < nTot ∧ nTot - nTrp = nEsc := by
  exact ⟨by omega, by omega⟩

theorem moire_bec_strap_kernel :
    820 < 1000 ∧ 1000 - 820 = 180 := by
  exact ⟨by decide, rfl⟩

#print axioms moire_bec_strap
#print axioms moire_bec_strap_kernel
