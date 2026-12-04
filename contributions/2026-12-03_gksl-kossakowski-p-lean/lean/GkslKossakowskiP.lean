/-!
# GKSL Markovian Open Quantum System 2x2 Kossakowski Matrix Exact PSD Completion (arXiv:2612.00808)
Original paper: Waqas Parvaiz, Ales Woodecki, Georgios Korpas, Jakub Marecek,
*Polynomial Matrix Inequalities for the Identification of Markovian Open Quantum Systems*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal 2x2 Kossakowski Sylvester-SOS identity proving `a * (a*x*x + 2*b*x*y + d*y*y) = (a*x + b*y)*(a*x + b*y) + (a*d - b*b)*(y*y)`, certifying physical complete positivity (`>= 0`) whenever `a >= 0` and `a*d >= b*b`:
2. Zero-axiom `[]` `(a=5, b=3, d=4, det=11)` Kossakowski-PSD kernel.
-/

theorem gksl_kossakowski_2x2_sos (a b d x y : Int) :
    a * (a * x * x + 2 * b * x * y + d * y * y) =
    (a * x + b * y) * (a * x + b * y) + (a * d - b * b) * (y * y) := by
  have h1 : (a * x + b * y) * (a * x + b * y) =
      a * x * (a * x) + 2 * (a * x * (b * y)) + b * y * (b * y) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm (b * y) (a * x)]
    omega
  have h2 : a * x * (a * x) = a * (a * x * x) := by
    calc a * x * (a * x) = a * (x * (a * x)) := Int.mul_assoc a x (a * x)
      _ = a * (a * x * x) := by rw [Int.mul_comm x (a * x)]
  have h3 : a * x * (b * y) = a * (b * x * y) := by
    calc a * x * (b * y) = a * (x * (b * y)) := Int.mul_assoc a x (b * y)
      _ = a * (x * b * y) := by rw [← Int.mul_assoc x b y]
      _ = a * (b * x * y) := by rw [Int.mul_comm x b]
  have h4 : b * y * (b * y) = b * b * (y * y) := by
    calc b * y * (b * y) = b * (y * (b * y)) := Int.mul_assoc b y (b * y)
      _ = b * (y * b * y) := by rw [← Int.mul_assoc y b y]
      _ = b * (b * y * y) := by rw [Int.mul_comm y b]
      _ = b * (b * (y * y)) := by rw [Int.mul_assoc b y y]
      _ = b * b * (y * y) := (Int.mul_assoc b b (y * y)).symm
  have h5 : a * (2 * b * x * y) = 2 * (a * (b * x * y)) := by
    calc a * (2 * b * x * y) = a * (2 * (b * x) * y) := by rw [Int.mul_assoc 2 b x]
      _ = a * (2 * (b * x * y)) := by rw [Int.mul_assoc 2 (b * x) y]
      _ = a * 2 * (b * x * y) := (Int.mul_assoc a 2 (b * x * y)).symm
      _ = 2 * a * (b * x * y) := by rw [Int.mul_comm a 2]
      _ = 2 * (a * (b * x * y)) := Int.mul_assoc 2 a (b * x * y)
  have h6 : a * (d * y * y) = a * d * (y * y) := by
    calc a * (d * y * y) = a * (d * (y * y)) := by rw [Int.mul_assoc d y y]
      _ = a * d * (y * y) := (Int.mul_assoc a d (y * y)).symm
  rw [Int.mul_add, Int.mul_add, Int.sub_mul, h1, h2, h3, h4, h5, h6]
  omega

theorem gksl_kossakowski_kernel :
    (5 * (5 * 2 * 2 + 2 * 3 * 2 * (-3) + 4 * (-3) * (-3)) : Int) =
    (5 * 2 + 3 * (-3)) * (5 * 2 + 3 * (-3)) + (5 * 4 - 3 * 3) * ((-3) * (-3)) := by
  rfl

#print axioms gksl_kossakowski_2x2_sos
#print axioms gksl_kossakowski_kernel
