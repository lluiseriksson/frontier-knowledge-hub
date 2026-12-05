/-!
# GLANCE Global-Local Brain-Language Alignment Convex Score Envelope (arXiv:2612.06225)
Original paper: Mehrnaz Asadi, Parsa Razmara, Saba A. Farahani, S. Alireza Seyyed Mousavi, Hung Cao, Amir M. Rahmani, Terence D. Sanger,
*GLANCE: Global-Local Alignment of Neural and Contextual Embeddings for Brain-Language Sentence Retrieval*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Global-Local Retrieval Envelope proving weighted global-contextual (`wG * sG`) and local-neural (`wL * sL`) alignment scores remain bounded inside `[(wG + wL) * min sG sL, (wG + wL) * max sG sL]`:
2. Zero-axiom `[]` `(100*74 <= 55*82 + 45*74 <= 100*82)` GLANCE kernel.
-/

theorem glance_brain_rt (wG wL sG sL : Nat) :
    (wG + wL) * min sG sL ≤ wG * sG + wL * sL ∧
    wG * sG + wL * sL ≤ (wG + wL) * max sG sL := by
  have l1 : wG * min sG sL ≤ wG * sG := Nat.mul_le_mul_left wG (by omega)
  have l2 : wL * min sG sL ≤ wL * sL := Nat.mul_le_mul_left wL (by omega)
  have u1 : wG * sG ≤ wG * max sG sL := Nat.mul_le_mul_left wG (by omega)
  have u2 : wL * sL ≤ wL * max sG sL := Nat.mul_le_mul_left wL (by omega)
  have d1 : (wG + wL) * min sG sL = wG * min sG sL + wL * min sG sL := Nat.add_mul wG wL _
  have d2 : (wG + wL) * max sG sL = wG * max sG sL + wL * max sG sL := Nat.add_mul wG wL _
  exact ⟨by omega, by omega⟩

theorem glance_brain_rt_kernel :
    (55 + 45) * min 82 74 ≤ 55 * 82 + 45 * 74 ∧
    55 * 82 + 45 * 74 ≤ (55 + 45) * max 82 74 := by
  exact ⟨by decide, by decide⟩

#print axioms glance_brain_rt
#print axioms glance_brain_rt_kernel
