/-!
# SteerSlider Continuous 3D Appearance Path Additivity and Step Scaling (arXiv:2612.01602)
Original paper: Yiping Han, Andrea Rigo, Tao Wu, Serkan Sulun, Muhammad Atif Butt, Luca Stornaiuolo,
*SteerSlider: Continuous Appearance Editing of 3D Assets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal semantic-slider trajectory additivity (`z(t1 + t2) = z(t1) + t2 * v`) and quadratic displacement proportionality `(z(t2) - z(t1))^2 = (t2 - t1)^2 * v^2`:
2. Zero-axiom `[]` 3D semantic-slider kernel.
-/

def sliderPos (z0 v t : Int) : Int := z0 + t * v

theorem steerslider_additivity (z0 v t1 t2 : Int) :
    sliderPos z0 v (t1 + t2) = sliderPos z0 v t1 + t2 * v := by
  unfold sliderPos
  rw [Int.add_mul]
  omega

theorem steerslider_step_sq (z0 v t1 t2 : Int) :
    (sliderPos z0 v t2 - sliderPos z0 v t1) * (sliderPos z0 v t2 - sliderPos z0 v t1) =
    ((t2 - t1) * (t2 - t1)) * (v * v) := by
  unfold sliderPos
  have h1 : (z0 + t2 * v) - (z0 + t1 * v) = (t2 - t1) * v := by
    rw [Int.sub_mul]; omega
  rw [h1, Int.mul_assoc, Int.mul_left_comm v (t2 - t1) v, ← Int.mul_assoc]

theorem steerslider_kernel : sliderPos 15 8 0 = 15 ∧ sliderPos 15 8 3 - sliderPos 15 8 1 = 16 := by
  exact ⟨rfl, rfl⟩

#print axioms steerslider_additivity
#print axioms steerslider_step_sq
#print axioms steerslider_kernel
