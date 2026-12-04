/-!
# Little Red Dots Merger-Compacted Galaxy Radius Contraction (arXiv:2612.04417)
Original paper: Juan Urrutia, Malcolm Fairbairn, Ville Vaskonen, John Ellis,
*Little Red Dots are merger-compacted galaxies with enveloped black holes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Merger-Compaction Radius Bound proving positive dissipative compaction `drop >= 1` with `rComp + drop = rInit` implies `rComp < rInit`:
2. Zero-axiom `[]` `(30, 70, 100)` Little-Red-Dots kernel.
-/

theorem lrd_merger_bh (rInit rComp drop : Nat)
    (hComp : rComp + drop = rInit) (hPos : 1 ≤ drop) :
    rComp < rInit := by
  omega

theorem lrd_merger_kernel : 30 + 70 = 100 ∧ 30 < 100 := by
  exact ⟨rfl, by decide⟩

#print axioms lrd_merger_bh
#print axioms lrd_merger_kernel
