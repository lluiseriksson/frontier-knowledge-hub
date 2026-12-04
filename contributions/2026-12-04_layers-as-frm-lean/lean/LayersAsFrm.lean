/-!
# LayersAsFrames RGBA Layer-Stack to Video-Frame Conservation (arXiv:2612.06004)
Original paper: Raghudeep Gadde, Manushree Vasu, Varun Jampani, Deepti Ghadiyaram,
*LayersAsFrames: Image Layer Decomposition as Video Generation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Layer-Frame Pixel Conservation proving decomposing a `hw >= 1` image into `nFg >= 1` foreground layers plus `1` background canvas yields `(nFg + 1) * hw = nFg * hw + hw` total synthesized RGBA pixels strictly exceeding a single flat image:
2. Zero-axiom `[]` `((4 + 1) * 1024 = 5120 > 1024)` LayersAsFrames kernel.
-/

theorem layers_as_frm (nFg hw : Nat) (hF : 1 ≤ nFg) (hP : 1 ≤ hw) :
    (nFg + 1) * hw = nFg * hw + hw ∧ hw < (nFg + 1) * hw := by
  have h1 : (nFg + 1) * hw = nFg * hw + hw := by rw [Nat.add_mul, Nat.one_mul]
  have hPos : 1 ≤ nFg * hw := by
    have hM : 1 * 1 ≤ nFg * hw := Nat.mul_le_mul hF hP
    omega
  exact ⟨h1, by omega⟩

theorem layers_as_frm_kernel : (4 + 1) * 1024 = 4 * 1024 + 1024 ∧ 1024 < 5 * 1024 := by
  exact ⟨rfl, by decide⟩

#print axioms layers_as_frm
#print axioms layers_as_frm_kernel
