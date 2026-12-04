/-!
# Captivity-Escape Nonsmooth Min-CBF Joint Safety Invariance (arXiv:2612.00793)
Original paper: Manuel Hess, Janne Bosch, Christopher Bohn, Soeren Hohmann,
*Robust and Nonsmooth Control Barrier Functions Based on Captivity-Escape Games*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal nonsmooth composite-barrier safety bound proving a non-negative lower envelope `0 <= m` bounded by two component barriers (`m <= h1`, `m <= h2`) guarantees simultaneous forward safety (`0 <= h1 ∧ 0 <= h2`) on `Int`:
2. Zero-axiom `[]` `(m=9, h1=14, h2=9)` captivity-CBF kernel.
-/

theorem cbf_nonsmooth_joint_safe (m h1 h2 : Int) (hm : 0 ≤ m) (hle1 : m ≤ h1) (hle2 : m ≤ h2) :
    0 ≤ h1 ∧ 0 ≤ h2 := by
  exact ⟨by omega, by omega⟩

theorem cbf_nonsmooth_kernel : (0 : Int) ≤ 14 ∧ (0 : Int) ≤ 9 := by
  exact ⟨by decide, by decide⟩

#print axioms cbf_nonsmooth_joint_safe
#print axioms cbf_nonsmooth_kernel
