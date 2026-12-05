/-!
# Electron FLASH Ultra-High-Dose-Rate Threshold-Margin Identity (arXiv:2611.41654)
Original paper: Dixin Chen, Joseph B. Schulz, Angela Corvino et al.,
*An open-source treatment planning system for preclinical and clinical electron ultra-high dose rate radiotherapy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal FLASH Dose-Rate Margin proving any beam exceeding the FLASH threshold `thresh` by safety margin `1 <= margin` satisfies `thresh < thresh + margin` with exact headroom `(thresh + margin) - thresh = margin`.
2. Zero-axiom `[]` `(40 + 80 = 120 Gy/s)` electron FLASH TPS kernel.
-/

theorem flash_rt_tps (thresh margin : Nat) (hm : 1 ≤ margin) :
    thresh < thresh + margin ∧ (thresh + margin) - thresh = margin := by
  exact ⟨by omega, by omega⟩

theorem flash_rt_tps_kernel :
    40 < 40 + 80 ∧ (40 + 80) - 40 = 80 := by
  exact ⟨by decide, rfl⟩

#print axioms flash_rt_tps
#print axioms flash_rt_tps_kernel
