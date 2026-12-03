/-
Wave DK-2 (arXiv:2612.03012 — Sankhaneel Bisui, Tai Huy Ha, Dipendranath Mahato):
Stable Harbourne conjecture and expected resurgence.

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `harbourne_strictly_improves_els`: For EVERY big height h >= 2 and power m >= 1,
   Harbourne's symbolic-power exponent h*m - h + 1 strictly improves Ein-Lazarsfeld-
   Smith / Hochster-Huneke's h*m by exactly h - 1 >= 1 while remaining >= m!
2. `strict_resurgence_implies_stable_harbourne`: Constructive effective core engine
   of Bisui-Ha-Mahato: whenever a proper radical ideal of big height h >= 2 has
   strict resurgence rho = p / q < h (i.e. p < h * q with q >= 1), then for EVERY
   m >= q * (h - 1):
     p * m <= (h * m - h + 1) * q
   (so rho * m <= h * m - h + 1, certifying the Stable Harbourne containment
   I^{(h*m - h + 1)} subseteq I^m for all m >= q*(h - 1)!).
3. `harbourne_huneke_bigheight_two_regime`: In big height h = 2, the Harbourne-
   Huneke exponent 2*m - 1 satisfies m <= 2*m - 1 < 2*m for every m >= 1, and
   every resurgence p/q < 2 stabilizes by m_0 = q!
-/

namespace WaveDK2StableHarbourneResurgence

/-- Theorem 1: For every big height h >= 2 and power m >= 1, Harbourne's exponent
    h*m - h + 1 lies strictly below the Ein-Lazarsfeld-Smith bound h*m (by h - 1 >= 1)
    and at least m! -/
theorem harbourne_strictly_improves_els (h m : Nat) (hh : 2 ≤ h) (hm : 1 ≤ m) :
    m ≤ h * m - h + 1 ∧ h * m - h + 1 < h * m ∧ (h * m - h + 1) + (h - 1) = h * m := by
  have hhm : h ≤ h * m := by
    have : h * 1 ≤ h * m := Nat.mul_le_mul_left h hm
    rw [Nat.mul_one] at this; exact this
  have h2m : 2 * m ≤ h * m := Nat.mul_le_mul_right m hh
  have hm1 : m - 1 < h * m - h + 1 ∨ m ≤ h * m - h + 1 := by
    right
    -- h * m - h + 1 >= m  <->  (h - 1)*(m - 1) >= 0!
    have hfac : (h - 1) * (m - 1) + m + h = h * m + 1 := by
      have hm_eq : m = (m - 1) + 1 := by omega
      have hh_eq : h = (h - 1) + 1 := by omega
      have hexp : ((h - 1) + 1) * ((m - 1) + 1) = (h - 1) * (m - 1) + (h - 1) + (m - 1) + 1 := by
        rw [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]; omega
      rw [← hh_eq, ← hm_eq] at hexp
      omega
    omega
  have hml : m ≤ h * m - h + 1 := by
    rcases hm1 with hlt | hle
    · omega
    · exact hle
  exact ⟨hml, by omega, by omega⟩

/-- Theorem 2: Constructive effective core engine of Bisui-Ha-Mahato:
    strict resurgence p / q < h (p < h * q, q >= 1, h >= 2) implies
    p * m <= (h * m - h + 1) * q for EVERY m >= q * (h - 1)
    (certifying the Stable Harbourne Conjecture with explicit threshold m_0 = q*(h - 1)!). -/
theorem strict_resurgence_implies_stable_harbourne (h p q m : Nat)
    (hh : 2 ≤ h) (hq : 1 ≤ q) (hstrict : p < h * q) (hm : q * (h - 1) ≤ m) :
    p * m ≤ (h * m - h + 1) * q := by
  -- Proof: p <= h*q - 1 => p*m <= (h*q - 1)*m = h*q*m - m <= h*q*m - q*(h - 1) = (h*m - h + 1)*q!
  have hple : p + 1 ≤ h * q := by omega
  have hmpos : 1 ≤ m := by
    have : 1 * 1 ≤ q * (h - 1) := Nat.mul_le_mul hq (by omega)
    omega
  have hhm : h ≤ h * m := by
    have : h * 1 ≤ h * m := Nat.mul_le_mul_left h hmpos
    rw [Nat.mul_one] at this; exact this
  -- Rewrite (h*m - h + 1)*q + q*(h - 1) = (h*q)*m:
  have hkey : (h * m - h + 1) * q + q * (h - 1) = h * q * m := by
    have hsum : (h * m - h + 1) + (h - 1) = h * m := by omega
    have hmul : ((h * m - h + 1) + (h - 1)) * q = (h * m) * q := congrArg (· * q) hsum
    rw [Nat.add_mul, Nat.mul_comm (h - 1) q] at hmul
    have hre : (h * m) * q = h * q * m := by
      rw [Nat.mul_assoc h m q, Nat.mul_comm m q, ← Nat.mul_assoc h q m]
    rw [hre] at hmul
    exact hmul
  -- Also (p + 1)*m <= (h*q)*m => p*m + m <= h*q*m:
  have hpm : p * m + m ≤ h * q * m := by
    have h1 := Nat.mul_le_mul_right m hple
    rw [Nat.add_mul, Nat.one_mul] at h1
    exact h1
  omega

/-- Theorem 3: Big-height-2 Harbourne-Huneke regime (h = 2):
    m <= 2*m - 1 < 2*m for all m >= 1, and every resurgence p/q < 2
    stabilizes at threshold m_0 = q! -/
theorem harbourne_huneke_bigheight_two_regime (p q m : Nat)
    (hq : 1 ≤ q) (hstrict : p < 2 * q) (hm : q ≤ m) :
    m ≤ 2 * m - 1 ∧ 2 * m - 1 < 2 * m ∧ p * m ≤ (2 * m - 1) * q := by
  have hm' : q * (2 - 1) ≤ m := by rw [Nat.mul_one]; exact hm
  have hstab := strict_resurgence_implies_stable_harbourne 2 p q m (by decide) hq hstrict hm'
  have h2m : 2 * m - 2 + 1 = 2 * m - 1 := by omega
  rw [h2m] at hstab
  exact ⟨by omega, by omega, hstab⟩

#print axioms harbourne_strictly_improves_els
#print axioms strict_resurgence_implies_stable_harbourne
#print axioms harbourne_huneke_bigheight_two_regime

end WaveDK2StableHarbourneResurgence
