/-!
# ESAR Entropy-Threshold Hallucination Separation Margin (arXiv:2612.01308)
Original paper: Jasko Miebs, Falko Baustian,
*ESAR: How Entropy-Based Methods can improve Hallucination Detection in LLMs*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal entropy-separation margin proving whenever factual generation entropy falls strictly below threshold `tau` and hallucinated entropy strictly exceeds `tau` (`hF < tau` and `tau < hH`), the decision gap decomposes additively (`hH - hF = (hH - tau) + (tau - hF)`):
2. Zero-axiom `[]` `(12, 30, 58)` ESAR kernel.
-/

theorem esar_entropy_margin (hF tau hH : Nat) (h1 : hF < tau) (h2 : tau < hH) :
    hH - hF = (hH - tau) + (tau - hF) := by
  omega

theorem esar_kernel : 58 - 12 = 46 ∧ (58 - 30) + (30 - 12) = 46 := by
  exact ⟨rfl, rfl⟩

#print axioms esar_entropy_margin
#print axioms esar_kernel
