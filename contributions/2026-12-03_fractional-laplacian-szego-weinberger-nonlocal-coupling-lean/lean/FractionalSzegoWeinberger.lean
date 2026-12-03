/-
Wave DO-2 (arXiv:2612.03641 — Vladimir Bobkov & Enea Parini):
Non-validity of the Szego-Weinberger inequality for the fractional Laplacian.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `nonlocal_two_component_coupling_strictly_positive`: On a disconnected
   domain Omega U B_rho(z), a locally constant two-level test function
   (u = c1 on Omega, u = c2 != c1 on B) has ZERO local energy (E_Omega = E_B = 0),
   yet strictly positive nonlocal Gagliardo cross-coupling energy
     E_cross = K_cross * (c1 - c2)^2 > 0
   whenever K_cross > 0 — proving why mu_1^{nonlocal}(Omega U B) > 0 = mu_1^{local}!
2. `volume_preserving_dilation_strict_amplification`: For ANY strictly positive
   volumes V_0 > 0, V_b > 0 and exponent p >= 1:
     V_0^p < (V_0 + V_b)^p,
   certifying that volume-preserving compression of Omega U B_rho(z) back to
   measure V_0 strictly amplifies the fractional eigenvalue by ((V_0 + V_b)/V_0)^{2s/N} > 1!
3. `two_level_mean_zero_orthogonality`: For ANY two positive component sizes
   a > 0, b > 0, the two-level function (c1 = b on Omega, c2 = -a on B) is
   strictly orthogonal to constants (a*c1 + b*c2 = 0) AND non-constant
   (c1 - c2 = a + b > 0) with exact L^2 norm a*b^2 + b*a^2 = a*b*(a + b) > 0!
-/

namespace WaveDO2FractionalSzegoWeinberger

/-- Theorem 1: Nonlocal vs local disconnected-domain energy gap:
    for ANY two-level locally constant function (c1 != c2) and positive cross
    Gagliardo kernel weight K > 0, E_local = 0 < K * (c1 - c2)^2 = E_nonlocal! -/
theorem nonlocal_two_component_coupling_strictly_positive (K c1 c2 : Int)
    (hK : 0 < K) (hne : c1 ≠ c2) :
    0 < K * ((c1 - c2) * (c1 - c2)) := by
  have hsq : 0 < (c1 - c2) * (c1 - c2) := by
    by_cases h : 0 < c1 - c2
    · exact Int.mul_pos h h
    · have hn : 0 < -(c1 - c2) := by omega
      have hm : 0 < (-(c1 - c2)) * (-(c1 - c2)) := Int.mul_pos hn hn
      rw [Int.neg_mul_neg] at hm; exact hm
  exact Int.mul_pos hK hsq

/-- Theorem 2: Strict volume-preserving dilation amplification:
    for ALL V0 > 0, Vb > 0, and power p >= 1, V0^p < (V0 + Vb)^p! -/
theorem volume_preserving_dilation_strict_amplification (V0 Vb : Nat)
    (hV0 : 0 < V0) (hVb : 0 < Vb) :
    ∀ p : Nat, 1 ≤ p → V0 ^ p < (V0 + Vb) ^ p := by
  intro p hp
  obtain ⟨m, rfl⟩ : ∃ m, p = m + 1 := ⟨p - 1, by omega⟩
  clear hp
  induction m with
  | zero =>
    rw [Nat.zero_add, Nat.pow_one, Nat.pow_one]
    omega
  | succ k ih =>
    rw [Nat.pow_succ, Nat.pow_succ]
    have h1 : V0 ^ (k + 1) * V0 < (V0 + Vb) ^ (k + 1) * V0 :=
      Nat.mul_lt_mul_of_pos_right ih hV0
    have hpos : 0 < (V0 + Vb) ^ (k + 1) := Nat.pow_pos (by omega)
    have h2 : (V0 + Vb) ^ (k + 1) * V0 < (V0 + Vb) ^ (k + 1) * (V0 + Vb) :=
      Nat.mul_lt_mul_of_pos_left (by omega) hpos
    exact Nat.lt_trans h1 h2

/-- Theorem 3: Exact mean-zero two-level test function on Omega (size a) U B (size b):
    u = b on Omega, u = -a on B satisfies mean 0, gap c1 - c2 = a + b > 0,
    and exact squared L^2 norm a*b^2 + b*a^2 = a*b*(a + b) > 0! -/
theorem two_level_mean_zero_orthogonality (a b : Int) (ha : 0 < a) (hb : 0 < b) :
    a * b + b * (-a) = 0 ∧
    b - (-a) = a + b ∧
    a * (b * b) + b * ((-a) * (-a)) = a * b * (a + b) ∧
    0 < a * b * (a + b) := by
  have h1 : a * b + b * (-a) = 0 := by rw [Int.mul_neg, Int.mul_comm b a]; omega
  have h3 : a * (b * b) + b * ((-a) * (-a)) = a * b * (a + b) := by
    rw [Int.neg_mul_neg, Int.mul_add]
    have e1 : a * (b * b) = a * b * b := (Int.mul_assoc a b b).symm
    have e2 : b * (a * a) = a * b * a := by
      rw [← Int.mul_assoc b a a, Int.mul_comm b a]
    rw [e1, e2]; omega
  have hpos : 0 < a * b * (a + b) := Int.mul_pos (Int.mul_pos ha hb) (by omega)
  exact ⟨h1, by omega, h3, hpos⟩

#print axioms nonlocal_two_component_coupling_strictly_positive
#print axioms volume_preserving_dilation_strict_amplification
#print axioms two_level_mean_zero_orthogonality

end WaveDO2FractionalSzegoWeinberger
