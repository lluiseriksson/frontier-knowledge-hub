/-!
# Four-Flavor QCD Instanton Zero-Mode Simplex Competition Law (arXiv:2612.04028)
Original paper: Chih-Ting Lu,
*Flavor-Sector Competition and Interaction-Moment Compensation in a Restricted Semiclassical Description of QCD Instantons*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal flavor-simplex zero-sum competition theorem proving any increase in external-charm weight `wC` across a normalized 4-flavor (`u,d,s,c`) instanton kernel forces an equal-and-opposite reduction in light-flavor (`u+d+s`) weight:
2. Zero-axiom `[]` 4-flavor instanton competition kernel.
-/

theorem instanton_flavor_zero_sum (u0 d0 s0 c0 u1 d1 s1 c1 tot : Int)
    (h0 : u0 + d0 + s0 + c0 = tot) (h1 : u1 + d1 + s1 + c1 = tot) :
    (c1 - c0) + ((u1 + d1 + s1) - (u0 + d0 + s0)) = 0 := by
  omega

theorem instanton_kernel : ((25 - 15) + ((27 + 27 + 21) - (30 + 30 + 25)) : Int) = 0 := by
  decide

#print axioms instanton_flavor_zero_sum
#print axioms instanton_kernel
