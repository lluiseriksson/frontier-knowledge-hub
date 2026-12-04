/-!
# Malware Binary-to-Image Lossless Byte-Grid Packing Conservation (arXiv:2612.05620)
Original paper: Saraga Sakthidharan, Naveen P J, Nandakrishna Giri, Vinod P, Antonino Nocera,
*The Binary Speaks: Fine-Tuning a Vision-Language Model to Identify and Describe Malware from its Bytes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Lossless Byte-Grid Packing proving choosing image height `h = (nBytes + w - 1) / w` for row width `w >= 1` guarantees `nBytes <= h * w` with padding strictly less than one scanline `h * w - nBytes < w`:
2. Zero-axiom `[]` `(nBytes = 1000, w = 32 -> h = 32, 1000 <= 1024, pad = 24 < 32)` binary-VLM kernel.
-/

theorem binary_vlm_malw (nBytes w : Nat) (hW : 1 ≤ w) :
    nBytes ≤ ((nBytes + w - 1) / w) * w ∧
    ((nBytes + w - 1) / w) * w - nBytes < w := by
  have hDiv := Nat.div_add_mod (nBytes + w - 1) w
  have hMod : (nBytes + w - 1) % w < w := Nat.mod_lt _ (by omega)
  have hComm : ((nBytes + w - 1) / w) * w = w * ((nBytes + w - 1) / w) := Nat.mul_comm _ _
  exact ⟨by omega, by omega⟩

theorem binary_vlm_malw_kernel :
    1000 ≤ ((1000 + 32 - 1) / 32) * 32 ∧ ((1000 + 32 - 1) / 32) * 32 - 1000 < 32 := by
  exact ⟨by decide, by decide⟩

#print axioms binary_vlm_malw
#print axioms binary_vlm_malw_kernel
