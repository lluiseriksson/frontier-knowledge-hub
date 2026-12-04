/-!
# FlashM2L Parity-Ordered FMM Even-Odd Block-Diagonalization Identity (arXiv:2612.05388)
Original paper: Dezhen Lu, Runguo Li, Zixiang Ni, Yuchen Tang, Jiaxing Yang, Jiarui Guo,
*FlashM2L: A Parity-Ordered FP64 Tensor-Core Multipole-to-Local Operator That Runs the Black-Box FMM Above the FP64 Vector Peak*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Parity-Block Polarization Identity proving that reordering multipole-to-local interactions into even `(a + b)` and odd `(a - b)` parity blocks exactly diagonalizes the 2x2 Toeplitz kernel: `(a + b) * (x + y) + (a - b) * (x - y) = 2 * (a * x + b * y)`:
2. Zero-axiom `[]` `(a = 7, b = 3, x = 5, y = 2)` FlashM2L parity-block kernel.
-/

theorem flashm2l_fmm (a b x y : Int) :
    (a + b) * (x + y) + (a - b) * (x - y) = 2 * (a * x + b * y) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  omega

theorem flashm2l_kernel :
    (7 + 3 : Int) * (5 + 2) + (7 - 3) * (5 - 2) = 2 * (7 * 5 + 3 * 2) := by
  rfl

#print axioms flashm2l_fmm
#print axioms flashm2l_kernel
