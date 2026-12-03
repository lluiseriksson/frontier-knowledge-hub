/-!
# Decoherence-Resilient Distributed Quantum Sensing Beyond SQL (arXiv:2612.02966)
Original paper: Dong-Hyun Kim, Ilhwan Kim, Yosep Kim, Seongjin Hong, Yong-Su Kim et al.,
*Decoherence-resilient distributed quantum sensing beyond the standard quantum limit*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal noisy-GHZ vs SQL Quantum-Fisher-Information (QFI) threshold equivalence:
   for `M >= 1` distributed sensor nodes and visibility `V = v / D` (`D > 0`),
   entangled QFI beats SQL (`(v^2) * M^2 > D^2 * M`) IF AND ONLY IF `v^2 * M > D^2`!
   (Pinpointing the exact visibility/node-count threshold where decoherence flips quantum advantage!)
2. Zero-axiom `[]` `(M=4, V=3/5 -> 9*16=144 > 100 beats SQL; M=2, V=1/2 -> 4 < 8 loses to SQL)` kernel.
-/

theorem distributed_qfi_beats_sql_iff_universal (v D M : Nat) (hM : 0 < M) :
    (D * D) * M < ((v * v) * M) * M ↔ D * D < (v * v) * M := by
  constructor
  · intro h
    match Nat.decLt (D * D) ((v * v) * M) with
    | isTrue ht => exact ht
    | isFalse hf =>
        have hle : (v * v) * M ≤ D * D := Nat.le_of_not_lt hf
        have hmul := Nat.mul_le_mul_right M hle
        omega
  · intro h
    exact Nat.mul_lt_mul_of_pos_right h hM

theorem dist_qsense_sql_kernel :
    ((5 * 5) * 4 < ((3 * 3) * 4) * 4) ∧ (((1 * 1) * 2) * 2 < (2 * 2) * 2) :=
  ⟨by decide, by decide⟩

#print axioms distributed_qfi_beats_sql_iff_universal
#print axioms dist_qsense_sql_kernel
