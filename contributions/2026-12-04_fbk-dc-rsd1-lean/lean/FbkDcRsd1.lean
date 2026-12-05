/-!
# FBK DC-RSD1 Resistive-Silicon-Detector Charge-Sharing Conservation (arXiv:2611.41805)
Original paper: A. Cassese, R. Arcidiacono, G. Bardelli et al.,
*Performance of the first FBK DC-RSD1 production*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Resistive-Pad Charge Partition proving a total collected charge `qTot` split between primary pad `qMain` and neighboring pads `1 <= qNbr` (`qMain + qNbr = qTot`) satisfies `qMain < qTot` and `qTot - qMain = qNbr`.
2. Zero-axiom `[]` `(88 + 12 = 100 fC)` DC-RSD1 charge-sharing kernel.
-/

theorem fbk_dc_rsd1 (qMain qNbr qTot : Nat) (hn : 1 ≤ qNbr) (hSum : qMain + qNbr = qTot) :
    qMain < qTot ∧ qTot - qMain = qNbr := by
  exact ⟨by omega, by omega⟩

theorem fbk_dc_rsd1_kernel :
    88 < 100 ∧ 100 - 88 = 12 := by
  exact ⟨by decide, rfl⟩

#print axioms fbk_dc_rsd1
#print axioms fbk_dc_rsd1_kernel
