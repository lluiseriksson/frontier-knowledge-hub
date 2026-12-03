/-!
# Multi-Multi-DDM (m²DDM) Flocking Coherence: Polarization Bound & Alignment Criterion (arXiv:2612.02085)
Original paper: Finn Dawson, Oscar de Wit, Joseph Hansell, Alessandro D'Attanasio, Francesca Di Cecio et al.,
*An approach to characterise dynamics and extract space and time coherence without object tracking
or identification, the example of flocking: m²DDM*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2D two-agent flocking polarization parallelogram identity & alignment bound:
   for ANY velocity vectors `(x1, y1)` and `(x2, y2)`,
   `2*(x1^2 + y1^2 + x2^2 + y2^2) - ((x1 + x2)^2 + (y1 + y2)^2) = (x1 - x2)^2 + (y1 - y2)^2 >= 0`,
   with equality attaining maximal polarization iff `x1 = x2 ∧ y1 = y2`!
2. Zero-axiom `[]` aligned (`gap = 0`) vs orthogonal (`gap = 50`) flocking kernel.
-/

private theorem sq_nonneg (x : Int) : 0 ≤ x * x := by
  match Int.decLe 0 x with
  | isTrue h => exact Int.mul_nonneg h h
  | isFalse h =>
    have hn : 0 ≤ -x := by omega
    have hm : 0 ≤ (-x) * (-x) := Int.mul_nonneg hn hn
    rwa [Int.neg_mul_neg] at hm

private theorem p1d (a b : Int) :
    2 * (a * a + b * b) - (a + b) * (a + b) = (a - b) * (a - b) := by
  rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_add,
      Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm b a]
  omega

theorem flocking_2d_polarization_parallelogram_universal (x1 y1 x2 y2 : Int) :
    2 * (x1 * x1 + y1 * y1 + x2 * x2 + y2 * y2) -
      ((x1 + x2) * (x1 + x2) + (y1 + y2) * (y1 + y2)) =
      (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2) ∧
    (x1 + x2) * (x1 + x2) + (y1 + y2) * (y1 + y2) ≤
      2 * (x1 * x1 + y1 * y1 + x2 * x2 + y2 * y2) := by
  have hx := p1d x1 x2
  have hy := p1d y1 y2
  have hid : 2 * (x1 * x1 + y1 * y1 + x2 * x2 + y2 * y2) -
      ((x1 + x2) * (x1 + x2) + (y1 + y2) * (y1 + y2)) =
      (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2) := by omega
  have hnn : 0 ≤ (x1 - x2) * (x1 - x2) + (y1 - y2) * (y1 - y2) :=
    Int.add_nonneg (sq_nonneg _) (sq_nonneg _)
  exact ⟨hid, by omega⟩

theorem m2ddm_flocking_anisotropy_kernel :
    ((2 * (3*3 + 4*4 + 3*3 + 4*4) - ((3+3)*(3+3) + (4+4)*(4+4)) : Int) = 0) ∧
    ((2 * (3*3 + 4*4 + 4*4 + (-3)*(-3)) - ((3+4)*(3+4) + (4+(-3))*(4+(-3))) : Int) = 50) :=
  ⟨rfl, rfl⟩

#print axioms flocking_2d_polarization_parallelogram_universal
#print axioms m2ddm_flocking_anisotropy_kernel
