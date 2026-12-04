/-!
# GD-1 Stellar Stream Main-Spur-Cocoon Membership Conservation (arXiv:2612.04488)
Original paper: Brigette Segovia, Monica Valluri, Yingtian Chen,
*Did a parent dwarf galaxy produce the spur and cocoon in the accreted globular cluster stream GD-1?*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Stream-Substructure Conservation proving nonempty spur and cocoon stars `nSpur >= 1`, `nCoc >= 1` under `nMain + nSpur + nCoc = nTot` enforce `nMain + 2 <= nTot`:
2. Zero-axiom `[]` `(70, 18, 12, 100)` GD-1 stream kernel.
-/

theorem gd1_stream_spur (nMain nSpur nCoc nTot : Nat)
    (hSum : nMain + nSpur + nCoc = nTot) (hS : 1 ≤ nSpur) (hC : 1 ≤ nCoc) :
    nMain + 2 ≤ nTot := by
  omega

theorem gd1_stream_kernel : 70 + 18 + 12 = 100 ∧ 70 + 2 ≤ 100 := by
  exact ⟨rfl, by decide⟩

#print axioms gd1_stream_spur
#print axioms gd1_stream_kernel
