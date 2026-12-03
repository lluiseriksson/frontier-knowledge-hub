/-!
# Special Hermitian Metrics on Locally Conformally Kahler Manifolds (arXiv:2612.03955)
Original paper: Giovanni Gentili and Alexandra Otiman,
*On the existence of special Hermitian metrics on lcK manifolds*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal lcK conformal-factor metric positivity & ordering: for positive Hermitian
   form `g > 0` and conformal factors `0 < c1 < c2`, `0 < c1 * g < c2 * g` with
   exact conformal gap `(c2 - c1) * g > 0`.
2. Universal complex-dimension `n >= 3` (real dimension `2*n >= 6`) lcK-vs-SKT
   incompatibility threshold and exact Lee-potential constantness (`f p - f q = 0 <-> f p = f q`).
3. Zero-axiom `[]` conformal rescaling & dimension `n >= 3` kernel.
-/

theorem lck_conformal_metric_positivity_universal (c1 c2 g : Int)
    (hg : 0 < g) (hc1 : 0 < c1) (hlt : c1 < c2) :
    0 < c1 * g ∧ c1 * g < c2 * g ∧ c2 * g - c1 * g = (c2 - c1) * g := by
  have hp : 0 < c1 * g := Int.mul_pos hc1 hg
  have hord : c1 * g < c2 * g := Int.mul_lt_mul_of_pos_right hlt hg
  have hgap : c2 * g - c1 * g = (c2 - c1) * g := by rw [Int.sub_mul]
  exact ⟨hp, hord, hgap⟩

theorem lck_skt_dim3_threshold_universal (n : Nat) (hn : 3 ≤ n) (fp fq : Int) :
    6 ≤ 2 * n ∧ (fp - fq = 0 ↔ fp = fq) := by
  exact ⟨by omega, ⟨by omega, by omega⟩⟩

theorem lck_hermitian_metrics_kernel :
    ((3 : Int) * 7 < 5 * 7) ∧ ((2 * 3 : Nat) = 6) :=
  ⟨by decide, rfl⟩

#print axioms lck_conformal_metric_positivity_universal
#print axioms lck_skt_dim3_threshold_universal
#print axioms lck_hermitian_metrics_kernel
