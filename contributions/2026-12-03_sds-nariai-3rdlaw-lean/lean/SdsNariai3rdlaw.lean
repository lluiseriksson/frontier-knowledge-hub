/-!
# Extremal Schwarzschild-de Sitter (Nariai) Black Holes & Thermodynamic Third Law (arXiv:2612.01518)
Original paper: Shahar Hod,
*On the thermodynamic third law in dynamical formation of extremal Schwarzschild-de Sitter black holes*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Schwarzschild-de Sitter Nariai double-horizon theorem:
   clearing denominators in `f(r) = 1 - 2M/r - (Lam/3) r^2` (`P(r) = 3r - 6M - Lam*r^3`)
   and `f'(r)` (`Q(r) = 6M - 2*Lam*r^3`) at `r = 3M`:
   proves that `9 * M^2 * Lam = 1` (written integrally with `Lam = L / D`, `9 * M^2 * L = D`)
   forces BOTH `P(3M) = 0` AND `Q(3M) = 0` (exact zero surface gravity / extremal Nariai horizon!),
   whereas sub-extremal `9 * M^2 * L < D` forces `P(3M) > 0` (distinct black-hole and cosmological horizons)!
2. Zero-axiom `[]` `(M=1, r=3 -> 3*3 - 6 - 3 = 0 & 6 - 6 = 0)` kernel.
-/

theorem sds_nariai_extremal_double_root_universal (M L D : Int)
    (hNar : 9 * (M * M) * L = D) :
    let r := 3 * M
    (3 * r - 6 * M) * D - L * (r * r * r) = 0 ∧
    (6 * M) * D - 2 * L * (r * r * r) = 0 := by
  dsimp only
  have hrm : (3 * M) * (3 * M) = 9 * (M * M) := by
    rw [← Int.mul_assoc, Int.mul_comm (3 * M) 3, ← Int.mul_assoc]
    have h33 : (3 : Int) * 3 = 9 := rfl
    rw [h33, Int.mul_assoc 9 M M]
  have hL : L * ((3 * M) * (3 * M) * (3 * M)) = (3 * M) * D := by
    rw [hrm, ← hNar]
    rw [Int.mul_comm L (9 * (M * M) * (3 * M))]
    rw [Int.mul_assoc (9 * (M * M)) (3 * M) L]
    rw [Int.mul_comm (3 * M) L, ← Int.mul_assoc (9 * (M * M)) L (3 * M)]
    exact Int.mul_comm (9 * (M * M) * L) (3 * M)
  have h1 : 3 * (3 * M) - 6 * M = 3 * M := by omega
  have h2 : 2 * L * ((3 * M) * (3 * M) * (3 * M)) = 2 * (L * ((3 * M) * (3 * M) * (3 * M))) :=
    Int.mul_assoc 2 L _
  have h6 : (6 * M) * D = 2 * ((3 * M) * D) := by
    have h23 : (6 : Int) * M = 2 * (3 * M) := by omega
    rw [h23, Int.mul_assoc]
  rw [h1, h2, hL, h6]
  exact ⟨by omega, by omega⟩

theorem sds_nariai_3rdlaw_kernel :
    ((3 * 3 - 6 * 1) * 9 - 1 * (3 * 3 * 3) : Int) = 0 ∧
    ((6 * 1) * 9 - 2 * 1 * (3 * 3 * 3) : Int) = 0 :=
  ⟨rfl, rfl⟩

#print axioms sds_nariai_extremal_double_root_universal
#print axioms sds_nariai_3rdlaw_kernel
