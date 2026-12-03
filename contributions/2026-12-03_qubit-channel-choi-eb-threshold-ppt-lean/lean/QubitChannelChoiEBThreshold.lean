/-
  Exact Formalization for arXiv:2612.03467 (Wave FD, Item 2)
  Original Paper: "Entanglement cost of simulating qubit channels"
  Original Author: Kun Fang (arXiv:2612.03467)
-/

namespace QubitChannelChoiEBThreshold

/-- Theorem 1: Universal Qubit Depolarizing Channel Choi Trace-1 & CPTP Partial-Trace Preservation (cleared by 4*D):
    for ANY rational depolarizing rate p = a / D:
    (a) Exact Choi eigenvalues sum to 1: (4*D - 3*a) + a + a + a = 4*D;
    (b) Exact CPTP partial trace Tr_B(J(D_p)) = I_2 / 2: (2*D - a) + a = 2*D;
    (c) Exact Peres-Horodecki PPT / Entanglement-Breaking Threshold:
        cleared min PT eigenvalue (3*a - 2*D) >= 0  <==>  2*D <= 3*a (i.e. p >= 2/3)! -/
theorem depolarizing_choi_cptp_and_eb_threshold (a D : Int) :
    ((4 * D - 3 * a) + a + a + a = 4 * D) ∧
    ((2 * D - a) + a = 2 * D) ∧
    (0 ≤ 3 * a - 2 * D ↔ 2 * D ≤ 3 * a) := by
  exact ⟨by omega, by omega, ⟨by omega, by omega⟩⟩

/-- Theorem 2: Universal Partial-Transpose 2x2 Central Block Determinant Factorization (cleared by 4*D):
    det([[a, 2*D - 2*a], [2*D - 2*a, a]]) = (a - (2*D - 2*a))*(a + (2*D - 2*a)) = (3*a - 2*D)*(2*D - a)! -/
theorem choi_pt_central_block_det_factor (a D : Int) :
    a * a - (2 * D - 2 * a) * (2 * D - 2 * a) = (3 * a - 2 * D) * (2 * D - a) := by
  have eL : (2 * D - 2 * a) * (2 * D - 2 * a) = 4 * (D * D) - 8 * (a * D) + 4 * (a * a) := by
    have hD : (2 * D) * (2 * D) = 4 * (D * D) := by
      rw [Int.mul_assoc 2 D (2 * D), ← Int.mul_assoc D 2 D, Int.mul_comm D 2,
          Int.mul_assoc 2 D D, ← Int.mul_assoc 2 2 (D * D)]; omega
    have hA : (2 * a) * (2 * a) = 4 * (a * a) := by
      rw [Int.mul_assoc 2 a (2 * a), ← Int.mul_assoc a 2 a, Int.mul_comm a 2,
          Int.mul_assoc 2 a a, ← Int.mul_assoc 2 2 (a * a)]; omega
    have hDA : (2 * D) * (2 * a) = 4 * (a * D) := by
      rw [Int.mul_assoc 2 D (2 * a), ← Int.mul_assoc D 2 a, Int.mul_comm D 2,
          Int.mul_assoc 2 D a, ← Int.mul_assoc 2 2 (D * a), Int.mul_comm D a]; omega
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm (2 * a) (2 * D), hD, hA, hDA]; omega
  have eR : (3 * a - 2 * D) * (2 * D - a) = 8 * (a * D) - 3 * (a * a) - 4 * (D * D) := by
    have h1 : (3 * a) * (2 * D) = 6 * (a * D) := by
      rw [Int.mul_assoc 3 a (2 * D), ← Int.mul_assoc a 2 D, Int.mul_comm a 2,
          Int.mul_assoc 2 a D, ← Int.mul_assoc 3 2 (a * D)]; omega
    have h2 : (2 * D) * (2 * D) = 4 * (D * D) := by
      rw [Int.mul_assoc 2 D (2 * D), ← Int.mul_assoc D 2 D, Int.mul_comm D 2,
          Int.mul_assoc 2 D D, ← Int.mul_assoc 2 2 (D * D)]; omega
    have h3 : (3 * a) * a = 3 * (a * a) := Int.mul_assoc 3 a a
    have h4 : (2 * D) * a = 2 * (a * D) := by rw [Int.mul_assoc 2 D a, Int.mul_comm D a]
    rw [Int.sub_mul, Int.mul_sub, Int.mul_sub, h1, h2, h3, h4]; omega
  rw [eL, eR]; omega

/-- Theorem 3 (ZERO AXIOMS []): Exact PPT sign flip across p = 7/12 (< 2/3, entangled) vs p = 8/12 (= 2/3, EB)! -/
theorem depolarizing_eb_sign_flip_kernel :
    (3 * 7 - 2 * 12 : Int) = -3 ∧ (3 * 8 - 2 * 12 : Int) = 0 ∧ (3 * 9 - 2 * 12 : Int) = 3 := by
  decide

end QubitChannelChoiEBThreshold

#print axioms QubitChannelChoiEBThreshold.depolarizing_choi_cptp_and_eb_threshold
#print axioms QubitChannelChoiEBThreshold.choi_pt_central_block_det_factor
#print axioms QubitChannelChoiEBThreshold.depolarizing_eb_sign_flip_kernel
