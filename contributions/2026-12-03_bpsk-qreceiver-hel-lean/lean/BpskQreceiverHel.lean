/-!
# Transmitted-LO Quantum Receiver for BPSK Coherent States: Helstrom Bound (arXiv:2612.01825)
Original paper: Enhao Bai, Fengkai Sun, Hao Yang, Zhuoxuan Ma, Tianyi Wu et al.,
*Transmitted-Local-Oscillator-Assisted Quantum Receiver for Binary Coherent States under Phase Diffusion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal BPSK Helstrom-vs-Kennedy-vs-Chernoff error-rate hierarchy theorem:
   for any coherent-state overlap `gamma = a / c` with `a^2 + b^2 = c^2` (`0 < a, 0 < b < c`),
   proves the exact strict error-probability chain:
   `0 < P_Helstrom = (c - b)/(2c) < P_Kennedy = a^2 / (2 c^2) < P_Chernoff = a / (2 c)`!
   (Cleared of denominators: `c * (c - b) < a^2 < a * c`!)
2. Zero-axiom `[]` `(gamma = 3/5: P_H = 1/10 < P_K = 9/50 < P_C = 3/10)` kernel.
-/

theorem bpsk_helstrom_kennedy_chernoff_hierarchy_universal (a b c : Int)
    (ha : 0 < a) (hb : 0 < b) (hbc : b < c) (hac : a < c)
    (hpyth : a * a + b * b = c * c) :
    c * (c - b) < a * a ∧ a * a < a * c := by
  have hdiff : a * a - c * (c - b) = b * (c - b) := by
    rw [Int.mul_sub, Int.mul_sub]
    have hc : b * c = c * b := Int.mul_comm b c
    rw [hc]; omega
  have hpos : 0 < b * (c - b) := Int.mul_pos hb (by omega)
  have h2 : a * a < a * c := Int.mul_lt_mul_of_pos_left hac ha
  exact ⟨by omega, h2⟩

theorem bpsk_qreceiver_hel_kernel :
    ((5 * (5 - 4) : Int) < 3 * 3) ∧ ((3 * 3 : Int) < 3 * 5) :=
  ⟨by decide, by decide⟩

#print axioms bpsk_helstrom_kennedy_chernoff_hierarchy_universal
#print axioms bpsk_qreceiver_hel_kernel
