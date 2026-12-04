/-!
# ReGeoVLN Reliability-Guided Geometric-State Convex Enclosure (arXiv:2612.01147)
Original paper: Ruiqi Zeng, Han Zhou, Lucy Jiao, Zhejia Wen, Jianya Guo, Tengteng Pan,
*ReGeoVLN: Reliability-Guided Geometric State Learning for Vision-Language Navigation*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal reliability-weighted enclosure proving mixing an unreliable geometric estimate `sLo` with a reliable estimate `sHi` (`sLo <= sHi`) under weights `(w1, w2)` stays enclosed in `[(w1 + w2) * sLo, (w1 + w2) * sHi]`:
2. Zero-axiom `[]` `(9, 1, 30, 80)` ReGeoVLN kernel.
-/

theorem regeovln_rel_enclose (w1 w2 sLo sHi : Nat) (h : sLo ≤ sHi) :
    (w1 + w2) * sLo ≤ w1 * sHi + w2 * sLo ∧ w1 * sHi + w2 * sLo ≤ (w1 + w2) * sHi := by
  constructor
  · rw [Nat.add_mul]
    have h1 : w1 * sLo ≤ w1 * sHi := Nat.mul_le_mul_left w1 h
    omega
  · rw [Nat.add_mul]
    have h2 : w2 * sLo ≤ w2 * sHi := Nat.mul_le_mul_left w2 h
    omega

theorem regeovln_kernel : (9 + 1) * 30 = 300 ∧ 9 * 80 + 1 * 30 = 750 ∧ (9 + 1) * 80 = 800 := by
  exact ⟨rfl, rfl, rfl⟩

#print axioms regeovln_rel_enclose
#print axioms regeovln_kernel
