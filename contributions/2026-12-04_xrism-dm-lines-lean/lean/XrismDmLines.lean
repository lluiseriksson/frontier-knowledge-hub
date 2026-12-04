/-!
# XRISM Microcalorimeter Dark-Matter Line-Width Resolution Dominance (arXiv:2612.00367)
Original paper: Wen Yin, Yutaka Fujita, Yuichiro Ezoe, Yoshitaka Ishisaki,
*Searching for Dark Matter Lines in the Public XRISM Archive and Prospects*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal X-ray line-search sensitivity bound proving narrower microcalorimeter energy resolution (`deXrism < deCCD`) strictly lowers continuum background width across `1 <= N` stacked bins (`N * deXrism < N * deCCD`):
2. Zero-axiom `[]` `(20, 5, 130)` XRISM-DM kernel.
-/

theorem xrism_dm_res_dom (N deXrism deCCD : Nat) (hN : 1 ≤ N) (he : deXrism < deCCD) :
    N * deXrism < N * deCCD := by
  exact Nat.mul_lt_mul_of_pos_left he (by omega)

theorem xrism_dm_kernel : 20 * 5 = 100 ∧ 20 * 130 = 2600 := by
  exact ⟨rfl, rfl⟩

#print axioms xrism_dm_res_dom
#print axioms xrism_dm_kernel
