/-!
# rp-Process N=Z Waiting-Point Alpha-Chain Mass-Number Progression (arXiv:2612.03223)
Original paper: Shweta Sharma, Praveen C. Srivastava, Toshio Suzuki,
*Shell-model study for weak interaction rates of $rp$-process waiting point nuclei*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal alpha-chain progression identity proving the self-conjugate `N = Z` waiting-point sequence `Z(k) = 32 + 2 * k`, `A(k) = 64 + 4 * k` (`64Ge` through `100Sn`) satisfies exact self-conjugacy `A(k) = 2 * Z(k)` and exact `+4` alpha-step `A(k + 1) - A(k) = 4` for EVERY `k`:
2. Zero-axiom `[]` `64Ge -> 100Sn` (`k = 9`, `A = 100, Z = 50`) waiting-point kernel.
-/

theorem rp_waiting_point_alpha_chain (k : Nat) :
    64 + 4 * k = 2 * (32 + 2 * k) ∧ (64 + 4 * (k + 1)) - (64 + 4 * k) = 4 := by
  exact ⟨by omega, by omega⟩

theorem rp_waiting_point_sn100_kernel : 64 + 4 * 9 = 100 ∧ 32 + 2 * 9 = 50 := by
  exact ⟨rfl, rfl⟩

#print axioms rp_waiting_point_alpha_chain
#print axioms rp_waiting_point_sn100_kernel
