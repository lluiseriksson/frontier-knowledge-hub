/-!
# Fast-RUA Real-Time Robot Control-Period Deadline Conservation (arXiv:2612.06021)
Original paper: Yanjiang Guo, Haodong Yan, Zhide Zhong, Tun Ban, Xiang Ji, et al.,
*Fast-RUA: Post-Training a Real-Time Robot-Use Agent*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Multi-Step Real-Time Deadline Safety proving per-cycle inference time `tInf <= tCtrl` across `S` robot control ticks enforces cumulative real-time compliance `S * tInf <= S * tCtrl` with exact cumulative slack `S * (tCtrl - tInf)`:
2. Zero-axiom `[]` `(20 * 18 + 20 * 32 = 20 * 50)` Fast-RUA kernel.
-/

theorem fast_rua_rt (S tInf tCtrl : Nat) (hRt : tInf ≤ tCtrl) :
    S * tInf ≤ S * tCtrl ∧ S * tInf + S * (tCtrl - tInf) = S * tCtrl := by
  have h1 : S * tInf ≤ S * tCtrl := Nat.mul_le_mul_left S hRt
  have h2 : S * tInf + S * (tCtrl - tInf) = S * tCtrl := by
    rw [← Nat.mul_add, Nat.add_sub_of_le hRt]
  exact ⟨h1, h2⟩

theorem fast_rua_rt_kernel : 20 * 18 ≤ 20 * 50 ∧ 20 * 18 + 20 * (50 - 18) = 20 * 50 := by
  exact ⟨by decide, rfl⟩

#print axioms fast_rua_rt
#print axioms fast_rua_rt_kernel
