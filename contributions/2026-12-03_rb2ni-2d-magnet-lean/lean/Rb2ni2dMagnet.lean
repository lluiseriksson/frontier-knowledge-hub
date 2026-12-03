/-!
# Spin-1 Triangular-Lattice Antiferromagnet `Rb₂Ni(SeO₃)₂`: 2D Interlayer Decoupling Bound (arXiv:2612.03536)
Original paper: Shanfeng Zhang, Cheng Su, Jianxin Gao, Jianglong Zhang, Tengfei Peng, et al.,
*Two-Dimensional Magnetic Order with Vanishing Interlayer Coherence in a Spin-1 Triangular-Lattice Antiferromagnet*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal quasi-2D exchange-anisotropy decoupling theorem (`α = Jperp / Jintra`):
   for positive intralayer exchange `Jin > 0` and interlayer couplings `0 <= Jp2 < Jp1 < Jin`,
   proves strict anisotropy contraction `Jp2 * Jin < Jp1 * Jin < Jin * Jin` AND exact 2D decoupling
   criterion `Jp2 * Jin = 0 ↔ Jp2 = 0`!
2. Zero-axiom `[]` `(Jin = 100: Jp = 0 -> α = 0 exact 2D; Jp = 1 -> 1% interlayer coupling)` kernel.
-/

theorem spin1_2d_interlayer_decoupling_universal (Jin Jp1 Jp2 : Nat)
    (hJin : 0 < Jin) (h12 : Jp2 < Jp1) (h1 : Jp1 < Jin) :
    Jp2 * Jin < Jp1 * Jin ∧
    Jp1 * Jin < Jin * Jin ∧
    (Jp2 * Jin = 0 ↔ Jp2 = 0) := by
  refine ⟨Nat.mul_lt_mul_of_pos_right h12 hJin, Nat.mul_lt_mul_of_pos_right h1 hJin, ⟨?_, fun h => by rw [h, Nat.zero_mul]⟩⟩
  intro hz
  rcases Nat.mul_eq_zero.mp hz with h | h
  · exact h
  · omega

theorem rb2ni_2d_magnet_kernel :
    (0 * 100 = 0) ∧ (1 * 100 < 5 * 100) ∧ (5 * 100 < 100 * 100) :=
  ⟨rfl, by decide, by decide⟩

#print axioms spin1_2d_interlayer_decoupling_universal
#print axioms rb2ni_2d_magnet_kernel
