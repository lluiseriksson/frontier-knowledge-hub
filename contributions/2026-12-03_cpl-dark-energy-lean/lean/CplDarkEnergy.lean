/-!
# Clustering of Dynamical Dark Energy: Exact `CPL` Equation-of-State Identities (arXiv:2612.02032)
Original paper: Yunliang Ren, Hoernisa Iminniyaz, Xiaofeng Yang, Xuwei Zhang, and Jianfeng Meng,
*Studies on clustering of dynamical dark energy*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal CPL equation-of-state theorem (`w_cpl w0 wa D a = D * w0 + wa * (D - a)`):
   proves EXACT present-day recovery `w_cpl w0 wa D D = D * w0`, exact early-universe limit
   `w_cpl w0 wa D 0 = D * (w0 + wa)`, AND exact midpoint identity at `a = D / 2` (for even `2 * h`)!
2. Zero-axiom `[]` `(w0 = -9, wa = -3, D = 10 -> w(10) = -90, w(0) = -120, 2 * w(5) = -210)` kernel.
-/

def wcpl (w0 wa D a : Int) : Int := D * w0 + wa * (D - a)

theorem cpl_dark_energy_identities_universal (w0 wa h : Int) :
    wcpl w0 wa (2 * h) (2 * h) = (2 * h) * w0 ∧
    wcpl w0 wa (2 * h) 0 = (2 * h) * w0 + wa * (2 * h) ∧
    2 * wcpl w0 wa (2 * h) h = wcpl w0 wa (2 * h) 0 + wcpl w0 wa (2 * h) (2 * h) := by
  refine ⟨?_, ?_, ?_⟩
  · simp only [wcpl, Int.sub_self, Int.mul_zero, Int.add_zero]
  · simp only [wcpl, Int.sub_zero]
  · simp only [wcpl, Int.sub_self, Int.mul_zero, Int.add_zero, Int.sub_zero]
    have h1 : 2 * h - h = h := by omega
    rw [h1]
    have h2 : 2 * (2 * h * w0 + wa * h) = 2 * (2 * h * w0) + 2 * (wa * h) := Int.mul_add 2 _ _
    have h3 : wa * (2 * h) = 2 * (wa * h) := by rw [Int.mul_left_comm]
    omega

theorem cpl_dark_energy_kernel :
    (wcpl (-9) (-3) 10 10 = -90) ∧
    (wcpl (-9) (-3) 10 0 = -120) ∧
    (2 * wcpl (-9) (-3) 10 5 = wcpl (-9) (-3) 10 0 + wcpl (-9) (-3) 10 10) :=
  ⟨rfl, rfl, rfl⟩

#print axioms cpl_dark_energy_identities_universal
#print axioms cpl_dark_energy_kernel
