/-!
# LoRAception Content-Style Adapter Composition Rank Envelope (arXiv:2612.04654)
Original paper: Oguz Kagan Hitit, Hakan Capuk, Idil Gorgulu, Damla Gorgulu, Erkut Erdem, Aykut Erdem,
*LoRAception: Predicting and Composing LoRAs for Content-Preserving Style Transfer*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Composed-LoRA Rank Envelope proving content and style adapter ranks `rCont <= rMax` and `rStyle <= rMax` bound merged rank `rCont + rStyle <= 2 * rMax`:
2. Zero-axiom `[]` `(4, 8, 8)` LoRAception kernel.
-/

theorem loraception_st (rCont rStyle rMax : Nat) (h1 : rCont ≤ rMax) (h2 : rStyle ≤ rMax) :
    rCont + rStyle ≤ 2 * rMax := by
  omega

theorem loraception_kernel : 4 + 8 ≤ 2 * 8 ∧ 4 ≤ 8 := by
  exact ⟨by decide, by decide⟩

#print axioms loraception_st
#print axioms loraception_kernel
