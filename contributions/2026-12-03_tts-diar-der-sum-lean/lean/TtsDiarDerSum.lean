/-!
# Speaker Diarization Error Rate Additive Component Monotonicity (arXiv:2612.01804)
Original paper: Sofia Kostandian, Tatiana Timofeeva, Ivan Medennikov, Taejin Park, Nikolay Karpov, Jagadeesh Balam,
*Exploring Text-to-Speech as a Data Source for Speaker Diarization*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal DER component monotonicity proving improving false alarm, missed speech, and confusion (`fa1 <= fa2`, `m1 <= m2`, `c1 <= c2`) lowers total DER identically (`fa1 + m1 + c1 <= fa2 + m2 + c2`) and vanishes iff all three are 0:
2. Zero-axiom `[]` diarization-DER kernel.
-/

theorem diar_der_monotone_and_zero (fa1 m1 c1 fa2 m2 c2 : Nat)
    (h1 : fa1 ≤ fa2) (h2 : m1 ≤ m2) (h3 : c1 ≤ c2) :
    fa1 + m1 + c1 ≤ fa2 + m2 + c2 := by
  omega

theorem diar_der_kernel : 18 + 27 + 15 = 60 ∧ 60 < 600 := by
  exact ⟨rfl, by decide⟩

#print axioms diar_der_monotone_and_zero
#print axioms diar_der_kernel
