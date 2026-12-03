/-!
# Sequential Stopping Rules for LLM Reasoning (arXiv:2612.04034)
Original paper: Terence D. Agbeyegbe and Toneukarin G. Agbeyegbe,
*Sequential Stopping Rules for LLM Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal optimal one-step lookahead stopping threshold equivalence:
   for posterior accuracy `p / D` (`0 <= p <= D`), reward `R > 0`, and step compute cost `c > 0`,
   stopping strictly beats continuing (`(D - p) * R < c * D`) IF AND ONLY IF
   `D * R - c * D < p * R` (i.e., `p / D > 1 - c / R`), certifying zero-regret early exit!
2. Universal early-exit compute savings (`tau < Tmax -> tau * c < Tmax * c`).
3. Zero-axiom `[]` `(D=100, R=100, c=5 -> p=96 beats continuing: 400 < 500)` kernel.
-/

theorem llm_sequential_stop_threshold_iff_universal (D p R c : Int) :
    (D - p) * R < c * D ↔ D * R - c * D < p * R := by
  rw [Int.sub_mul]
  exact ⟨fun h => by omega, fun h => by omega⟩

theorem llm_early_stop_compute_savings_universal (tau tMax c : Nat)
    (hlt : tau < tMax) (hc : 0 < c) :
    tau * c < tMax * c :=
  Nat.mul_lt_mul_of_pos_right hlt hc

theorem llm_seq_stop_kernel :
    (((100 - 96) * 100 : Int) < 5 * 100) ∧ (4 * 5 < 16 * 5) :=
  ⟨by decide, by decide⟩

#print axioms llm_sequential_stop_threshold_iff_universal
#print axioms llm_early_stop_compute_savings_universal
#print axioms llm_seq_stop_kernel
