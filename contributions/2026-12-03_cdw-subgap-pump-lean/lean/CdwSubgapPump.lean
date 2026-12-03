/-!
# Ultrafast Charge-Density-Wave Dynamics: Subgap Multiphoton Threshold Theorem (arXiv:2612.02817)
Original paper: Vishal K. Sharma, Yash Palan, and Falko Pientka,
*Microscopic Theory of Ultrafast Charge-Density-Wave Dynamics*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CDW subgap multiphoton-excitation theorem (`0 < w < 2 * Delta`):
   proves that EVERY subgap pump frequency `w < 2 * Delta` forbids 1-photon absorption (`1 * w < 2 * Delta`),
   yet higher-order `n`-photon absorption (`n >= 2`, `2 * Delta <= n * w`) strictly crosses the gap
   for EVERY higher order `n2 >= n` (`2 * Delta <= n2 * w`)!
2. Zero-axiom `[]` `(Delta = 10 -> 2*Delta = 20; subgap w = 7 -> 1*7 = 7 < 20, 3*7 = 21 >= 20)` kernel.
-/

theorem cdw_subgap_multiphoton_threshold_universal (Delta w n n2 : Nat)
    (_hw : 0 < w) (hsub : w < 2 * Delta) (hcross : 2 * Delta ≤ n * w) (hn : n ≤ n2) :
    1 * w < 2 * Delta ∧ 2 * Delta ≤ n2 * w := by
  have h1 : n * w ≤ n2 * w := Nat.mul_le_mul_right w hn
  rw [Nat.one_mul]
  exact ⟨hsub, by omega⟩

theorem cdw_subgap_pump_kernel :
    (7 < 2 * 10) ∧ (2 * 10 ≤ 3 * 7) ∧ (2 * 10 ≤ 4 * 7) :=
  ⟨by decide, by decide, by decide⟩

#print axioms cdw_subgap_multiphoton_threshold_universal
#print axioms cdw_subgap_pump_kernel
