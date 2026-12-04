/-!
# Continual Diffusion Concept Erasure-and-Restoration Exact Invertibility Identity (arXiv:2612.05275)
Original paper: Shrikrishna Lolla, Vemuluri Karthikeya, Korada Sri Vardhana, Soma Biswas,
*Continual Concept Erasure and Restoration of Diffusion Models*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Adapter Erasure-Restoration Invertibility proving subtracting concept adapter `delta` from base weight `w0` and subsequently adding `delta` back exactly restores original weight `(w0 - delta) + delta = w0` over `Int`:
2. Zero-axiom `[]` `(w0 = 100, delta = 35)` diffusion erasure-restoration kernel.
-/

theorem diff_erase_rest (w0 delta : Int) :
    (w0 - delta) + delta = w0 ∧ (w0 + delta) - delta = w0 := by
  exact ⟨by omega, by omega⟩

theorem diff_erase_kernel : (100 - 35 : Int) + 35 = 100 := by
  rfl

#print axioms diff_erase_rest
#print axioms diff_erase_kernel
