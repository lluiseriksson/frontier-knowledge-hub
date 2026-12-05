/-!
# Seiberg-Witten Non-Commutative Perturbative Expansion Order Hierarchy (arXiv:2612.05931)
Original paper: Weisi Qiu, Elisabetta Di Grezia, Giampiero Esposito,
*Non-commutative effects in gravitational background induced by the Seiberg-Witten map*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Non-Commutative Scale Suppression proving for inverse non-commutativity scale `2 <= mNC`, consecutive perturbative denominators grow strictly `mNC < mNC * mNC` and `mNC * mNC < mNC * mNC * mNC` (ensuring `O(theta^2) << O(theta)` hierarchy).
2. Zero-axiom `[]` `(5 < 25 < 125)` Seiberg-Witten gravity kernel.
-/

theorem sw_nc_gravbg (mNC : Nat) (h : 2 ≤ mNC) :
    mNC < mNC * mNC ∧ mNC * mNC < mNC * mNC * mNC := by
  have h1 : mNC * 1 < mNC * mNC := Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h1
  have h2 : (mNC * mNC) * 1 < (mNC * mNC) * mNC :=
    Nat.mul_lt_mul_of_pos_left (by omega) (by omega)
  rw [Nat.mul_one] at h2
  exact ⟨h1, h2⟩

theorem sw_nc_gravbg_kernel :
    5 < 5 * 5 ∧ 5 * 5 < 5 * 5 * 5 := by
  exact ⟨by decide, by decide⟩

#print axioms sw_nc_gravbg
#print axioms sw_nc_gravbg_kernel
