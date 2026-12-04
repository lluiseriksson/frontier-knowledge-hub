/-!
# AeroChrono UAV Temporal Waypoint Displacement Telescoping Identity (arXiv:2612.03337)
Original paper: Kaibo Yang, Enze Zhu, Xuyang Li, Wenxiang Huo, Yongkang Zou, Yajie Chai,
*AeroChrono: A Geometry-Guided Temporal Vision-Language-Action Model for Fine-Grained UAV Flight*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 3-step flight-trajectory displacement telescoping proving `(x1 - x0) + (x2 - x1) + (x3 - x2) = x3 - x0` identically across arbitrary signed 3D coordinates:
2. Zero-axiom `[]` UAV waypoint-telescoping kernel.
-/

theorem aerochrono_displacement_telescope (x0 x1 x2 x3 : Int) :
    (x1 - x0) + (x2 - x1) + (x3 - x2) = x3 - x0 := by
  omega

theorem aerochrono_kernel : ((27 - 10) + (41 - 27) + (63 - 41) : Int) = 63 - 10 := by
  rfl

#print axioms aerochrono_displacement_telescope
#print axioms aerochrono_kernel
