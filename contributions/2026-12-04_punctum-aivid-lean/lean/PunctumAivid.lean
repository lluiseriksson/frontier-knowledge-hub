/-!
# Punctum Selective Video-Evidence Token Extraction Savings (arXiv:2612.05684)
Original paper: Haojin He, Hao Tan, Zichang Tan, Ajian Liu, Sergio Escalera, Jun Wan,
*Punctum: Selective Token Extraction and Evidence Adaptation for AI-Generated Video Detection*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Selective-Token Video Reduction proving extracting `kEvid < nFull` salient evidence tokens per frame across `F >= 1` frames strictly shrinks total sequence budget `F * kEvid < F * nFull` by exact `F * (nFull - kEvid)`:
2. Zero-axiom `[]` `(16 * 32 + 16 * 224 = 16 * 256)` Punctum kernel.
-/

theorem punctum_aivid (F kEvid nFull : Nat) (hF : 1 ≤ F) (hK : kEvid < nFull) :
    F * kEvid < F * nFull ∧ F * kEvid + F * (nFull - kEvid) = F * nFull := by
  have h1 : F * kEvid < F * nFull := Nat.mul_lt_mul_of_pos_left hK (by omega)
  have h2 : F * kEvid + F * (nFull - kEvid) = F * nFull := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hK)]
  exact ⟨h1, h2⟩

theorem punctum_aivid_kernel : 16 * 32 < 16 * 256 ∧ 16 * 32 + 16 * (256 - 32) = 16 * 256 := by
  exact ⟨by decide, rfl⟩

#print axioms punctum_aivid
#print axioms punctum_aivid_kernel
