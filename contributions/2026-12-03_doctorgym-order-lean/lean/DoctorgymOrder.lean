/-!
# DoctorGym Hypothesis-Driven Clinical Diagnostic Order-Cost Savings (arXiv:2612.03266)
Original paper: Ziqian Wang, Jinli Suo,
*DoctorGym: Beyond Complete-Chart Shortcuts---Benchmarking Clinical Agents from Autonomous Diagnostic Inquiry to Verified Order Execution*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal diagnostic-stewardship savings proving ordering `k <= N` targeted lab/imaging tests of unit cost `c` instead of an exhaustive `N`-test chart saves exact `(N - k) * c`:
2. Zero-axiom `[]` 24-test-to-7-order DoctorGym kernel.
-/

theorem doctorgym_selective_order_savings (k N c : Nat) (h : k ≤ N) :
    N * c - k * c = (N - k) * c := by
  have h1 : k * c + (N - k) * c = N * c := by
    rw [← Nat.add_mul, Nat.add_sub_of_le h]
  omega

theorem doctorgym_kernel : 24 * 150 - 7 * 150 = (24 - 7) * 150 := by
  rfl

#print axioms doctorgym_selective_order_savings
#print axioms doctorgym_kernel
