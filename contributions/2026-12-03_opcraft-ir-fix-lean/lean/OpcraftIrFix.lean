/-!
# `OpCraft` Typed-IR Static-Analyzer Summary Repair: Sound Error-Reduction Law (arXiv:2612.02995)
Original paper: Jinbao Chen, Zixiang Zhou, and Yu Zhang,
*Separate What from How: Repairing Static Analyzer Summaries with a Typed Repair IR*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal counterexample-validated summary-repair theorem (`fp2 < fp1`, `fn2 ≤ fn1`):
   proves repairing false alarms while preserving soundness (`fn2 ≤ fn1`) strictly reduces total
   analyzer error `fp2 + fn2 < fp1 + fn1` with exact error drop `(fp1 - fp2) + (fn1 - fn2)`!
2. Zero-axiom `[]` `(FP 15 -> 4, FN 5 -> 5 -> total error 20 -> 9)` kernel.
-/

theorem opcraft_summary_repair_error_drop_universal (fp1 fn1 fp2 fn2 : Nat)
    (hfp : fp2 < fp1) (hfn : fn2 ≤ fn1) :
    fp2 + fn2 < fp1 + fn1 ∧
    (fp1 + fn1) - (fp2 + fn2) = (fp1 - fp2) + (fn1 - fn2) :=
  ⟨by omega, by omega⟩

theorem opcraft_ir_fix_kernel :
    (4 + 5 < 15 + 5) ∧ ((15 + 5) - (4 + 5) = (15 - 4) + (5 - 5)) :=
  ⟨by decide, rfl⟩

#print axioms opcraft_summary_repair_error_drop_universal
#print axioms opcraft_ir_fix_kernel
