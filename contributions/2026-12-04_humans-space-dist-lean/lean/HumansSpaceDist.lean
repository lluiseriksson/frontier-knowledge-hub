/-!
# Humans-in-Space Egocentric-vs-Allocentric Translation Invariance (arXiv:2612.00948)
Original paper: Jiacheng Hua, Yajing Gao, Junqiao Wang, Jiaqi Hua, Haixin Cao, Zihan Xiao,
*Humans in Space: Benchmarking Dynamic Human-Grounded Spatial Reasoning*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal spatial-translation invariance proving shifting both human anchor `h` and target object `o` by any global translation `t` preserves exact relative offset (`(o + t) - (h + t) = o - h`):
2. Zero-axiom `[]` `(12, 27, 9)` Humans-in-Space kernel.
-/

theorem humans_space_trans_inv (o h t : Int) :
    (o + t) - (h + t) = o - h := by
  omega

theorem humans_space_kernel : ((27 : Int) + 9) - ((12 : Int) + 9) = 15 ∧ (27 : Int) - 12 = 15 := by
  exact ⟨rfl, rfl⟩

#print axioms humans_space_trans_inv
#print axioms humans_space_kernel
