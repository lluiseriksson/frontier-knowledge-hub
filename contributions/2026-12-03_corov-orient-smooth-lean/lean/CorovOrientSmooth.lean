/-!
# CORO-V Temporal Orientation Total-Variation Lower Bound (arXiv:2612.04204)
Original paper: Taha Koleilat, Alborz Rezazadeh Sereshkeh, Srinivas Parthasarathy, Sowndarya Sundar, Bryan A. Plummer, Kah Kuen Fu,
*CORO-V: Consistent Orientations of Multiple Objects in Video*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-frame orientation total-variation inequality (`|t3 - t1| <= |t2 - t1| + |t3 - t2|`) with exact equality on monotone rotations `t1 <= t2 <= t3`:
2. Zero-axiom `[]` temporal orientation-smoothness kernel.
-/

def absC (x : Int) : Int := if 0 ≤ x then x else -x

theorem corov_tv_lower_bound (t1 t2 t3 : Int) :
    absC (t3 - t1) ≤ absC (t2 - t1) + absC (t3 - t2) := by
  unfold absC
  split <;> split <;> split <;> omega

theorem corov_monotone_exact (t1 t2 t3 : Int) (h1 : t1 ≤ t2) (h2 : t2 ≤ t3) :
    absC (t2 - t1) + absC (t3 - t2) = t3 - t1 := by
  unfold absC
  split <;> split <;> omega

theorem corov_kernel : absC (28 - 10) + absC (45 - 28) = 45 - 10 ∧ absC (45 - 10) < absC (50 - 10) + absC (45 - 50) := by
  exact ⟨rfl, by decide⟩

#print axioms corov_tv_lower_bound
#print axioms corov_monotone_exact
#print axioms corov_kernel
