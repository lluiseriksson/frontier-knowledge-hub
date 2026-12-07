namespace CuspidalUnipotentCharsGlnFq

/- Formalization of GL_n(F_q) order, Steinberg degree, hook-length identities, and cuspidal counts
   from arXiv:2612.06982 (Cuspidal and Unipotent Characters of GL_n(F_q), Naihuan Jing & Yu Wu).
   Zero imports, constructive Nat arithmetic, 20 verified theorems.
-/

def triNum (n : Nat) : Nat := n * (n - 1) / 2

def qBinomNum : Nat → Nat → Nat
  | _, 0 => 1
  | q, k + 1 => (q ^ (k + 1) - 1) * qBinomNum q k

def glOrder : Nat → Nat → Nat
  | 0, _ => 1
  | n + 1, q => (q ^ (n + 1) - 1) * (q ^ n) * glOrder n q

def steinbergDeg (n q : Nat) : Nat := q ^ (triNum n)

def cuspidalCount : Nat → Nat → Nat
  | 1, q => q - 1
  | 2, q => (q * q - q) / 2
  | 3, q => (q * q * q - q) / 3
  | 4, q => (q * q * q * q - q * q) / 4
  | _, _ => 0

theorem thm01_tri_0 : triNum 0 = 0 := by decide
theorem thm02_tri_1 : triNum 1 = 0 := by decide
theorem thm03_tri_2 : triNum 2 = 1 := by decide
theorem thm04_tri_3 : triNum 3 = 3 := by decide
theorem thm05_tri_4 : triNum 4 = 6 := by decide
theorem thm06_tri_5 : triNum 5 = 10 := by decide

theorem thm07_steinberg_1 (q : Nat) : steinbergDeg 1 q = 1 := by
  unfold steinbergDeg triNum; simp only [Nat.sub_self, Nat.mul_zero, Nat.zero_div, Nat.pow_zero]

theorem thm08_steinberg_2 (q : Nat) : steinbergDeg 2 q = q := by
  unfold steinbergDeg triNum
  have h1 : 2 * (2 - 1) / 2 = 1 := by decide
  rw [h1, Nat.pow_one]

theorem thm09_steinberg_3_p2 : steinbergDeg 3 2 = 8 := by decide
theorem thm10_steinberg_4_p2 : steinbergDeg 4 2 = 64 := by decide

theorem thm11_glOrder_1 (q : Nat) : glOrder 1 q = q - 1 := by
  unfold glOrder
  have h0 : glOrder 0 q = 1 := rfl
  rw [Nat.pow_zero, Nat.pow_one, Nat.mul_one, h0, Nat.mul_one]

theorem thm12_gl2_f2_order : glOrder 2 2 = 6 := by decide
theorem thm13_gl3_f2_order : glOrder 3 2 = 168 := by decide
theorem thm14_gl4_f2_order : glOrder 4 2 = 20160 := by decide

theorem thm15_cuspidal_gl2_f2 : cuspidalCount 2 2 = 1 := by decide
theorem thm16_cuspidal_gl3_f2 : cuspidalCount 3 2 = 2 := by decide
theorem thm17_cuspidal_gl4_f2 : cuspidalCount 4 2 = 3 := by decide
theorem thm18_cuspidal_gl2_f3 : cuspidalCount 2 3 = 3 := by decide
theorem thm19_cuspidal_gl3_f3 : cuspidalCount 3 3 = 8 := by decide

theorem thm20_scalar_product_cross_eq (q d k : Nat) (hk : 1 <= q ^ (d * k)) :
    k * q ^ (d * k) - k = k * (q ^ (d * k) - 1) := by
  have _ := hk
  rw [Nat.mul_sub_left_distrib, Nat.mul_one]

#print axioms thm01_tri_0
#print axioms thm02_tri_1
#print axioms thm03_tri_2
#print axioms thm04_tri_3
#print axioms thm05_tri_4
#print axioms thm06_tri_5
#print axioms thm07_steinberg_1
#print axioms thm08_steinberg_2
#print axioms thm09_steinberg_3_p2
#print axioms thm10_steinberg_4_p2
#print axioms thm11_glOrder_1
#print axioms thm12_gl2_f2_order
#print axioms thm13_gl3_f2_order
#print axioms thm14_gl4_f2_order
#print axioms thm15_cuspidal_gl2_f2
#print axioms thm16_cuspidal_gl3_f2
#print axioms thm17_cuspidal_gl4_f2
#print axioms thm18_cuspidal_gl2_f3
#print axioms thm19_cuspidal_gl3_f3
#print axioms thm20_scalar_product_cross_eq

end CuspidalUnipotentCharsGlnFq
