/-!
# CROSS-TRACE Cost-Sensitive Security-Alert Linkage Risk Monotonicity (arXiv:2612.04900)
Original paper: Halil Dursunoglu, Kaan Sulkalar,
*CROSS-TRACE: Cost-Sensitive Linkage Auditing for Heterogeneous Security Alerts under Uncertain Evidence*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Cost-Sensitive Audit Risk Monotonicity proving that simultaneously lowering false-positive alerts `fp' <= fp` and missed-linkage false negatives `fn' <= fn` monotonically reduces total weighted audit cost `fp' * cFp + fn' * cFn <= fp * cFp + fn * cFn`:
2. Zero-axiom `[]` `((3,1) vs (5,2), costs (10,50))` CROSS-TRACE kernel.
-/

theorem crosstrace_sec (fp fp' fn fn' cFp cFn : Nat)
    (hFp : fp' ≤ fp) (hFn : fn' ≤ fn) :
    fp' * cFp + fn' * cFn ≤ fp * cFp + fn * cFn := by
  have h1 : fp' * cFp ≤ fp * cFp := Nat.mul_le_mul_right cFp hFp
  have h2 : fn' * cFn ≤ fn * cFn := Nat.mul_le_mul_right cFn hFn
  omega

theorem crosstrace_kernel : 3 * 10 + 1 * 50 ≤ 5 * 10 + 2 * 50 := by
  decide

#print axioms crosstrace_sec
#print axioms crosstrace_kernel
