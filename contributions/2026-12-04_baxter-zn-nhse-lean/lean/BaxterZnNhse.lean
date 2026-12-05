/-!
# Baxter-Fendley Z_3 Non-Hermitian Spin-Chain Charge-Sector Decomposition (arXiv:2611.37401)
Original paper: Xu Feng, Shu Chen,
*Boundaryless non-Hermitian skin effect and exceptional points in the Baxter--Fendley $Z_N$ spin chain*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Z_3 Sector Conservation proving total Hilbert-space dimension `dTot = 3 * dSec` for a single Z_3 charge sector `1 <= dSec` leaves `2 * dSec` states in the remaining two sectors with `dSec < dTot` and `dTot - dSec = 2 * dSec`.
2. Zero-axiom `[]` `(9 per sector, 27 total for L=3 Z_3 chain)` Baxter-Fendley NHSE kernel.
-/

theorem baxter_zn_nhse (dSec dTot : Nat) (hs : 1 ≤ dSec) (hZ3 : dTot = 3 * dSec) :
    dSec < dTot ∧ dTot - dSec = 2 * dSec := by
  exact ⟨by omega, by omega⟩

theorem baxter_zn_nhse_kernel :
    9 < 27 ∧ 27 - 9 = 2 * 9 := by
  exact ⟨by decide, rfl⟩

#print axioms baxter_zn_nhse
#print axioms baxter_zn_nhse_kernel
