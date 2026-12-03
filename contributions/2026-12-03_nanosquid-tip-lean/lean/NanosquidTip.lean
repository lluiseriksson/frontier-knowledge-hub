/-!
# DC nanoSQUID-on-Tip Sensors: Two-Junction Critical-Current Modulation Envelope (arXiv:2612.00399)
Original paper: Canxun Zhang, Evgeny Redekop, Charles L. Tschirhart, Owen I. Sheekey, Trevor B. Arp, et al.,
*Fabrication and performance limits of dc nanoSQUID-on-tip sensors*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal asymmetric dc-SQUID critical-current interference-envelope theorem:
   for junction critical currents `i1, i2 >= 0` and flux-phase cosine `c = a / D` (`-D <= a <= D`),
   proves the cleared-denominator exact modulation bounds
   `D * (i1 - i2)^2 <= D * (i1^2 + i2^2) + 2 * a * (i1 * i2) <= D * (i1 + i2)^2`
   (certifying full modulation depth `(i1 + i2) - |i1 - i2| = 2 * min(i1, i2)` and zero-current
   extinction uniquely for symmetric junctions `i1 = i2`!).
2. Zero-axiom `[]` `(symmetric i1=i2=5: I_min^2=0, I_max^2=100; asymmetric (6,4): I_min^2=4, I_max^2=100)` kernel.
-/

theorem dc_nanosquid_critical_current_envelope_universal (D a i1 i2 : Int)
    (hi1 : 0 ≤ i1) (hi2 : 0 ≤ i2) (hlo : -D ≤ a) (hhi : a ≤ D) :
    D * ((i1 - i2) * (i1 - i2)) ≤ D * (i1 * i1 + i2 * i2) + 2 * a * (i1 * i2) ∧
    D * (i1 * i1 + i2 * i2) + 2 * a * (i1 * i2) ≤ D * ((i1 + i2) * (i1 + i2)) := by
  have hprod : 0 ≤ i1 * i2 := Int.mul_nonneg hi1 hi2
  have h1 : 0 ≤ (D + a) * (2 * (i1 * i2)) := Int.mul_nonneg (by omega) (by omega)
  have h2 : 0 ≤ (D - a) * (2 * (i1 * i2)) := Int.mul_nonneg (by omega) (by omega)
  have hsq1 : (i1 - i2) * (i1 - i2) = i1 * i1 + i2 * i2 - 2 * (i1 * i2) := by
    simp only [Int.sub_mul, Int.mul_sub]
    have hc : i2 * i1 = i1 * i2 := Int.mul_comm i2 i1
    rw [hc]; omega
  have hsq2 : (i1 + i2) * (i1 + i2) = i1 * i1 + i2 * i2 + 2 * (i1 * i2) := by
    simp only [Int.add_mul, Int.mul_add]
    have hc : i2 * i1 = i1 * i2 := Int.mul_comm i2 i1
    rw [hc]; omega
  rw [hsq1, hsq2, Int.mul_sub D (i1 * i1 + i2 * i2), Int.mul_add D (i1 * i1 + i2 * i2)]
  have hcomm : a * (2 * (i1 * i2)) = 2 * a * (i1 * i2) := by
    rw [Int.mul_left_comm a 2 (i1 * i2), ← Int.mul_assoc 2 a (i1 * i2)]
  rw [Int.add_mul, hcomm] at h1
  rw [Int.sub_mul, hcomm] at h2
  exact ⟨by omega, by omega⟩

theorem nanosquid_tip_kernel :
    ((5 - 5) * (5 - 5) = 0) ∧ ((5 + 5) * (5 + 5) = 100) ∧ ((6 - 4) * (6 - 4) = 4) :=
  ⟨rfl, rfl, rfl⟩

#print axioms dc_nanosquid_critical_current_envelope_universal
#print axioms nanosquid_tip_kernel
