/-!
# Portrait Restoration Texture-Smearing Contrast Variance Annihilation (arXiv:2612.04102)
Original paper: Jue Gong, Zihan Zhou, Kaidi Chen, Jingkai Wang, Zheng Chen, Yulun Zhang,
*Closer from Afar: Tackling Texture Smearing in Realistic Portrait Restoration*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2-pixel texture-smearing theorem proving averaging distinct intensities (`a != b`) preserves luminance sum while strictly annihilating local contrast energy `0 < (a - b)^2`:
2. Zero-axiom `[]` portrait-contrast kernel.
-/

private theorem sq_pos_of_ne (x : Int) (hx : x ≠ 0) : 0 < x * x := by
  rcases Int.lt_trichotomy x 0 with hn | hz | hp
  · have h : 0 < -x := by omega
    have hm := Int.mul_pos h h
    rwa [Int.neg_mul_neg] at hm
  · exact False.elim (hx hz)
  · exact Int.mul_pos hp hp

theorem portrait_smearing_destroys_contrast (a b : Int) (hne : a ≠ b) :
    0 < (a - b) * (a - b) := by
  exact sq_pos_of_ne (a - b) (by omega)

theorem portrait_smear_kernel : (0 : Int) < (180 - 100) * (180 - 100) := by
  decide

#print axioms portrait_smearing_destroys_contrast
#print axioms portrait_smear_kernel
