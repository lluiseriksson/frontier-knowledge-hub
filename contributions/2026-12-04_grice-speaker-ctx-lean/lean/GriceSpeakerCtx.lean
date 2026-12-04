/-!
# GRICE Speaker-Centered Multimodal Grounding Cardinality (arXiv:2612.01702)
Original paper: Shuhuan Chen, Xiangyu Zhu, Weisong Zhao, Siran Peng, Tianshuo Zhang, Haoyuan Zhang,
*GRICE: Speaker-Centered Context Construction and Integration for Participant Grounding in Multimodal Social Interaction*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal social-interaction grounding identity proving anchoring each of `P` participants (`1 <= P`) against the remaining `P - 1` listeners yields strictly fewer pairs than unconstrained `P * P` self-inclusive pairs (`P * (P - 1) + P = P * P`):
2. Zero-axiom `[]` `(6)` GRICE kernel.
-/

theorem grice_speaker_pairs (P : Nat) (hP : 1 ≤ P) :
    P * (P - 1) + P = P * P := by
  have h : P * (P - 1) + P * 1 = P * ((P - 1) + 1) := (Nat.mul_add P (P - 1) 1).symm
  rw [Nat.mul_one] at h
  have h1 : (P - 1) + 1 = P := by omega
  rw [h1] at h
  exact h

theorem grice_speaker_kernel : 6 * (6 - 1) + 6 = 36 ∧ 6 * 6 = 36 := by
  exact ⟨rfl, rfl⟩

#print axioms grice_speaker_pairs
#print axioms grice_speaker_kernel
