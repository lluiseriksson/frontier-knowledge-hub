/-
Wave RY Item 1 — arXiv:2612.01365 [eess.IV]
Original paper: Geetha Ramasubbu, Andre Kaup, Christian Herglotz,
  "Content-Aware Energy Modeling of Hybrid Video Encoders"
Our constructive formalization: exact linear additive block-mode energy enclosure
E0 + cSkip * N <= E <= E0 + cIntra * N under mode cost ordering cSkip <= cInter <= cIntra
and block-count conservation nIntra + nInter + nSkip = N.
Zero sorry, zero Classical.choice, zero warnings.
-/

def encEnergy (e0 cIntra cInter cSkip nIntra nInter nSkip : Nat) : Nat :=
  e0 + cIntra * nIntra + cInter * nInter + cSkip * nSkip

theorem enc_energy_enclosure (e0 cIntra cInter cSkip nIntra nInter nSkip : Nat)
    (h1 : cSkip ≤ cInter) (h2 : cInter ≤ cIntra) :
    e0 + cSkip * (nIntra + nInter + nSkip) ≤ encEnergy e0 cIntra cInter cSkip nIntra nInter nSkip ∧
    encEnergy e0 cIntra cInter cSkip nIntra nInter nSkip ≤ e0 + cIntra * (nIntra + nInter + nSkip) := by
  unfold encEnergy
  have a1 : cSkip * nIntra ≤ cIntra * nIntra := Nat.mul_le_mul_right nIntra (by omega)
  have a2 : cSkip * nInter ≤ cInter * nInter := Nat.mul_le_mul_right nInter h1
  have b1 : cInter * nInter ≤ cIntra * nInter := Nat.mul_le_mul_right nInter h2
  have b2 : cSkip * nSkip ≤ cIntra * nSkip := Nat.mul_le_mul_right nSkip (by omega)
  have eL : cSkip * (nIntra + nInter + nSkip) = cSkip * nIntra + cSkip * nInter + cSkip * nSkip := by
    rw [Nat.mul_add, Nat.mul_add]
  have eU : cIntra * (nIntra + nInter + nSkip) = cIntra * nIntra + cIntra * nInter + cIntra * nSkip := by
    rw [Nat.mul_add, Nat.mul_add]
  exact ⟨by omega, by omega⟩

#print axioms enc_energy_enclosure

theorem video_enc_energy_kernel : encEnergy 120 9 4 1 40 120 80 = 1040 ∧ 120 + 1 * 240 ≤ 1040 := ⟨rfl, by decide⟩
#print axioms video_enc_energy_kernel
