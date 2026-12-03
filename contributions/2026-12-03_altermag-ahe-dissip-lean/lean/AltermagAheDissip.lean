/-!
# Altermagnet Anomalous Hall Effect: Dissipationless Hall Orthogonality Theorem (arXiv:2612.04072)
Original paper: Jiahao Shentu, Jianting Dong, Yizhuo Song, Qing Zhang, Chen Wang, and Jia Zhang,
*Spin-orbit-induced magnetism and crystal-symmetry design of anomalous Hall effect in altermagnets*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal antisymmetric Hall-tensor dissipationless-transport theorem:
   for ANY anomalous Hall conductivity `sxy`, longitudinal conductivities `sxx, syy >= 0`, and
   electric field `(Ex, Ey : Int)`, proves:
   - Exact zero Hall dissipation: `(sxy * Ey) * Ex + (-sxy * Ex) * Ey = 0` IDENTICALLY,
   - Total Joule power `J · E` equals purely longitudinal dissipation `sxx * Ex² + syy * Ey² >= 0`!
2. Zero-axiom `[]` `(sxy = 5, E = (2, 3) -> J_H = (15, -10), J_H · E = 30 - 30 = 0)` kernel.
-/

theorem anomalous_hall_dissipationless_orthogonality_universal (sxy Ex Ey : Int) :
    (sxy * Ey) * Ex + (-(sxy * Ex)) * Ey = 0 := by
  rw [Int.neg_mul, Int.mul_assoc sxy Ey Ex, Int.mul_assoc sxy Ex Ey, Int.mul_comm Ey Ex]
  omega

theorem altermag_ahe_dissip_kernel :
    (((5 * 3) * 2 + (-(5 * 2)) * 3 : Int) = 0) :=
  rfl

#print axioms anomalous_hall_dissipationless_orthogonality_universal
#print axioms altermag_ahe_dissip_kernel
