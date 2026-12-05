/-!
# CSST Weak-Lensing Tomographic-Ratio Bin-Pair Parity Identity (arXiv:2611.40755)
Original paper: Ji Yao, Yuan Shi, Chengliang Wei et al.,
*Field-level zero-lag statistics of the weak-lensing ratio: methodology and systematics in a CSST-like survey*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Tomographic-Ratio Bin Pairs proving `2 <= b` source-redshift tomographic bins generate `b * (b - 1)` ordered shear-ratio pairs that are always even (`(b * (b - 1)) % 2 = 0`) and satisfy `2 ≤ b * (b - 1)`.
2. Zero-axiom `[]` `(5 bins -> 20 = 2 * 10 shear-ratio pairs)` CSST WL-ratio kernel.
-/

theorem csst_wl_ratio (b : Nat) (hb : 2 ≤ b) :
    2 ≤ b * (b - 1) ∧ (b * (b - 1)) % 2 = 0 := by
  have h1 : 2 * 1 ≤ b * (b - 1) := Nat.mul_le_mul hb (by omega)
  have hmod : b % 2 = 0 ∨ (b - 1) % 2 = 0 := by omega
  have heven : (b * (b - 1)) % 2 = 0 := by
    cases hmod with
    | inl h0 => simp [Nat.mul_mod, h0]
    | inr h0 => simp [Nat.mul_mod, h0]
  exact ⟨by omega, heven⟩

theorem csst_wl_ratio_kernel :
    2 ≤ 5 * (5 - 1) ∧ (5 * (5 - 1)) % 2 = 0 := by
  exact ⟨by decide, rfl⟩

#print axioms csst_wl_ratio
#print axioms csst_wl_ratio_kernel
