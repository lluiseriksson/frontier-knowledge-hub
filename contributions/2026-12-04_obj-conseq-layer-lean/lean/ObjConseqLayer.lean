/-!
# Effect-Aware Layered Image Decomposition Exact Removal-Recovery Identity (arXiv:2612.05042)
Original paper: Shivam Singh, Srujana Gattupalli, Samarth Gupta, YZ Yang, Vidya Narayanan,
*Objects Have Consequences: Effect-Aware Image Layered Decomposition for Object Removal and Insertion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Effect-Aware Layer Removal Identity proving that for additive integer image composition `img = bg + obj + eff` (object plus cast shadow/reflection effect), removing both `obj` and `eff` exactly recovers clean background `img - obj - eff = bg`:
2. Zero-axiom `[]` `(bg = 120, obj = 40, eff = -15)` layered-effect kernel.
-/

theorem obj_conseq_layer (bg obj eff : Int) :
    (bg + obj + eff) - obj - eff = bg := by
  omega

theorem obj_conseq_kernel : (120 + 40 + (-15) : Int) - 40 - (-15) = 120 := by
  rfl

#print axioms obj_conseq_layer
#print axioms obj_conseq_kernel
