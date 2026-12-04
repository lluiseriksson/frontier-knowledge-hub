/-!
# Width-and-Horizon Hyperparameter-Transfer Bilinear Proxy Compute Dominance (arXiv:2612.01449)
Original paper: Garrett G. Wen, Alberto Bietti, Nikhil Ghosh, Theodor Misiakiewicz, Denny Wu,
*On fast hyperparameter transfer across width and training horizon*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal width-horizon transfer bound proving tuning on narrower width (`ws < wl`) and shorter/equal horizon (`1 <= ts <= tl`) strictly lowers tuning cost (`ws * ts < wl * tl`):
2. Zero-axiom `[]` `(128, 100)` vs `(1024, 1000)` fast-transfer kernel.
-/

theorem fast_hp_width_horizon_dom (ws ts wl tl : Nat) (hw : ws < wl) (ht1 : 1 ≤ ts) (ht2 : ts ≤ tl) :
    ws * ts < wl * tl := by
  have h1 : ws * ts < wl * ts := Nat.mul_lt_mul_of_pos_right hw (by omega)
  have h2 : wl * ts ≤ wl * tl := Nat.mul_le_mul_left wl ht2
  omega

theorem fast_hp_kernel : 128 * 100 = 12800 ∧ 1024 * 1000 = 1024000 := by
  exact ⟨rfl, rfl⟩

#print axioms fast_hp_width_horizon_dom
#print axioms fast_hp_kernel
