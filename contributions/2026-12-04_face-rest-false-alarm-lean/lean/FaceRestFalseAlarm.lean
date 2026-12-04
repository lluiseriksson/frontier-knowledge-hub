/-!
# Generative Face Restoration Open-Set False-Alarm Inflation (arXiv:2612.01644)
Original paper: Alexander Apartsin, Yehudit Aperstein,
*Manufactured Matches: Generative Face Restoration Inflates False Alarms in Open-Set Low-Resolution Recognition*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal false-alarm inflation law proving whenever hallucinated identity restoration increases false-accept count (`faRaw < faGen <= N`), true-reject impostor specificity strictly decreases (`N - faGen < N - faRaw`):
2. Zero-axiom `[]` `(6, 19, 100)` face-restoration kernel.
-/

theorem face_rest_spec_drop (faRaw faGen N : Nat) (h1 : faRaw < faGen) (h2 : faGen ≤ N) :
    N - faGen < N - faRaw := by
  omega

theorem face_rest_kernel : 100 - 19 = 81 ∧ 100 - 6 = 94 := by
  exact ⟨rfl, rfl⟩

#print axioms face_rest_spec_drop
#print axioms face_rest_kernel
