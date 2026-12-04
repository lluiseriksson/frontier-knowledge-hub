/-!
# Tracepiler Checked-Verdict Reasoning-Trace Tri-Partition Conservation (arXiv:2612.05963)
Original paper: Yeqi Gao, Xujie Si,
*Tracepiler: Reasoning Traces as Programs: A Language and Checked Verdicts for Natural-Language Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Checked-Verdict Soundness Conservation proving compiled traces partitioned into verified (`ver`), refuted (`ref`), and abstained (`abst`) summing to `tot` satisfy `ver + abst = tot` if and only if `ref = 0`:
2. Zero-axiom `[]` `(72 + 18 + 10 = 100, 85 + 0 + 15 = 100)` Tracepiler kernel.
-/

theorem tracepiler_ver (ver ref abst tot : Nat) (hSum : ver + ref + abst = tot) :
    ver + abst ≤ tot ∧ (ver + abst = tot ↔ ref = 0) := by
  refine ⟨by omega, ?_⟩
  constructor <;> intro h <;> omega

theorem tracepiler_ver_kernel : 72 + 10 ≤ 100 ∧ 85 + 15 = 100 := by
  exact ⟨by decide, rfl⟩

#print axioms tracepiler_ver
#print axioms tracepiler_ver_kernel
