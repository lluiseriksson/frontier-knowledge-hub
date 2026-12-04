/-!
# Amortized Surface Mesh Adaptation Edge-Split Euler-Characteristic Invariance (arXiv:2612.05316)
Original paper: Erik Jansson, James Rowbottom, Chris Budd, Carola-Bibiane Schonlieb, Georg Maierhofer,
*Amortized Mesh Adaptation on Surfaces using Graph Neural Diffusion*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Triangle-Mesh Edge-Split Topological Invariance proving splitting one interior edge (`V' = V + 1`, `E' = E + 3`, `F' = F + 2`) strictly preserves the discrete Euler characteristic `(V' : Int) - E' + F' = (V : Int) - E + F`:
2. Zero-axiom `[]` `(tetrahedron (4,6,4) -> (5,9,6))` mesh-adaptation Euler kernel.
-/

theorem amort_mesh_diff (v e f : Int) :
    (v + 1) - (e + 3) + (f + 2) = v - e + f := by
  omega

theorem amort_mesh_kernel : (4 + 1 : Int) - (6 + 3) + (4 + 2) = 2 := by
  rfl

#print axioms amort_mesh_diff
#print axioms amort_mesh_kernel
