/-!
# Lip-Reading-Supervised Latent Diffusion Viseme-Intelligibility Gain Bound (arXiv:2612.05183)
Original paper: Kaloyan Chernev (Aifnet),
*Lip Readers Are Good Teachers but Blind Critics: Lip-Reading-Supervised Latent Diffusion for a Photoreal Digital Human*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lip-Sync Intelligibility Gain proving reducing lip-reading word errors by `gain >= 1` (`eLip + gain = eBase <= nWords`) strictly increases correctly lip-read words `nWords - eBase < nWords - eLip`:
2. Zero-axiom `[]` `(eLip = 18, gain = 17, eBase = 35, nWords = 100)` lip-reading diffusion kernel.
-/

theorem lipread_diff_dh (eLip gain eBase nWords : Nat)
    (hDrop : eLip + gain = eBase) (hPos : 1 ≤ gain) (hCap : eBase ≤ nWords) :
    eLip < eBase ∧ nWords - eBase < nWords - eLip := by
  exact ⟨by omega, by omega⟩

theorem lipread_diff_kernel : 18 + 17 = 35 ∧ 100 - 35 < 100 - 18 := by
  exact ⟨rfl, by decide⟩

#print axioms lipread_diff_dh
#print axioms lipread_diff_kernel
