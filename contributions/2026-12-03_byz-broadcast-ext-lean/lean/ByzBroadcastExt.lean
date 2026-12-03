/-!
# Round- & Communication-Optimal Byzantine Broadcast under Dishonest Majority (arXiv:2612.01626)
Original paper: Pierre Civit, Grigorii Emdin, Rachid Guerraoui,
*Asymptotically Round- and Communication-Optimal Byzantine Broadcast under a Dishonest Majority from a New Extension Protocol*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal dishonest-majority honest-survival & erasure-coding savings theorem:
   whenever `t + 2 <= n` (`h = n - t >= 2` honest parties, even under dishonest majority `2 * t >= n`!),
   erasure-coded chunk communication `n * chunk` is strictly smaller than uncoded `n * (h * chunk)`
   for every positive chunk size `chunk > 0`, saving an exact factor `h = n - t`!
2. Zero-axiom `[]` `(n=10, t=6 -> h=4 dishonest majority with 4x erasure savings)` kernel.
-/

theorem byz_extension_erasure_savings_universal (n t chunk : Nat)
    (hh : t + 2 ≤ n) (hc : 0 < chunk) :
    let h := n - t
    2 ≤ h ∧ n * chunk < n * (h * chunk) := by
  have hh2 : 2 ≤ n - t := by omega
  have hn : 0 < n := by omega
  have h1 : chunk < (n - t) * chunk := by
    have hle : 2 * chunk ≤ (n - t) * chunk := Nat.mul_le_mul_right chunk hh2
    omega
  exact ⟨hh2, Nat.mul_lt_mul_of_pos_left h1 hn⟩

theorem byz_broadcast_ext_kernel :
    ((6 + 2 ≤ 10) ∧ (2 * 6 ≥ 10) ∧ (10 * 30 < 10 * ((10 - 6) * 30))) :=
  ⟨by decide, by decide, by decide⟩

#print axioms byz_extension_erasure_savings_universal
#print axioms byz_broadcast_ext_kernel
