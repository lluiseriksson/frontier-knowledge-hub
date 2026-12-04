/-!
# Frozen-VLA Variable Residual-Authority Action-Envelope Bound (arXiv:2612.05206)
Original paper: Shohei Kamiguchi, Fabio Cuccaro, Cristian C. Beltran Hernandez, Masashi Hamaya,
*Dual-Channel Human Intervention Learning and Variable Residual Authority for Frozen-VLA Residual RL*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Residual-Authority Envelope Bound proving clamping signed RL residual `r` to variable authority `[-alpha, alpha]` (`-alpha <= r ∧ r <= alpha`) guarantees executed command `aVla + r` stays inside `[aVla - alpha, aVla + alpha]`:
2. Zero-axiom `[]` `(aVla = 100, r = -12, alpha = 20)` residual-authority kernel.
-/

theorem var_res_auth_vla (aVla r alpha : Int)
    (hLo : -alpha ≤ r) (hHi : r ≤ alpha) :
    aVla - alpha ≤ aVla + r ∧ aVla + r ≤ aVla + alpha := by
  exact ⟨by omega, by omega⟩

theorem var_res_auth_kernel :
    (100 - 20 : Int) ≤ 100 + (-12) ∧ (100 + (-12) : Int) ≤ 100 + 20 := by
  exact ⟨by decide, by decide⟩

#print axioms var_res_auth_vla
#print axioms var_res_auth_kernel
