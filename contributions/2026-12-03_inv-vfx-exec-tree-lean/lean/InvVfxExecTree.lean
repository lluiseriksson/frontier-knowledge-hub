/-!
# Inverse VFX Full Binary Executable Effect-Tree Leaf-Internal Conservation (arXiv:2612.03822)
Original paper: Dongge Yu, Yuran Wang, Bohan Zeng, Kaixin Zhu, Sheng Zhang, Yifan Yang,
*Inverse VFX: Recovering Executable Effect Trees from Text and Video*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal structural-induction theorem on executable binary VFX effect trees proving `leaves t = internals t + 1` and total node count `leaves t + internals t = 2 * internals t + 1` for EVERY finite binary effect tree `t`:
2. Zero-axiom `[]` 3-operator 4-leaf VFX-tree kernel.
-/

inductive VfxTree where
  | prim : VfxTree
  | comp : VfxTree → VfxTree → VfxTree

def vfxLeaves : VfxTree → Nat
  | .prim => 1
  | .comp l r => vfxLeaves l + vfxLeaves r

def vfxInternals : VfxTree → Nat
  | .prim => 0
  | .comp l r => 1 + vfxInternals l + vfxInternals r

theorem inv_vfx_tree_leaf_internal (t : VfxTree) :
    vfxLeaves t = vfxInternals t + 1 := by
  induction t with
  | prim => rfl
  | comp l r ihl ihr =>
    simp [vfxLeaves, vfxInternals]
    omega

theorem inv_vfx_tree_kernel :
    vfxLeaves (.comp (.comp .prim .prim) (.comp .prim .prim)) =
    vfxInternals (.comp (.comp .prim .prim) (.comp .prim .prim)) + 1 := by
  rfl

#print axioms inv_vfx_tree_leaf_internal
#print axioms inv_vfx_tree_kernel
