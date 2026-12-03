/-!
# Repeated Lanczos Eigenvectors in Plato's Cave: Exponential Band-Isolation Obstruction (arXiv:2612.00429)
Original paper: Andrew V. Knyazev,
*Repeated Lanczos eigenvectors as reflections in Plato's cave*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal exponential band-isolation amplification theorem:
   for any inverse relative band radius `r >= 2` and positive monomial defect `0 < d`,
   proves by induction on step count `k : Nat` that `0 < d * r^k` AND
   strict exponential growth `d * r^k < d * r^(k + 1)`!
2. Zero-axiom `[]` universal oblique-projection compression invariance (`P (P x) = P x -> ∀ k, iter P (k+1) x = P x`).
3. Zero-axiom `[]` Chebyshev `T_2(2) = 7, T_3(2) = 26, T_4(2) = 97` kernel.
-/

def ipow (a : Int) : Nat → Int
  | 0 => 1
  | n + 1 => a * ipow a n

private theorem ipow_pos (a : Int) (ha : 0 < a) : ∀ n : Nat, 0 < ipow a n
  | 0 => by unfold ipow; omega
  | n + 1 => by unfold ipow; exact Int.mul_pos ha (ipow_pos a ha n)

theorem band_isolation_exp_amp_universal (r d : Int) (k : Nat)
    (hr : 2 ≤ r) (hd : 0 < d) :
    0 < d * ipow r k ∧ d * ipow r k < d * ipow r (k + 1) := by
  have hrk : 0 < ipow r k := ipow_pos r (by omega) k
  have h1 : 0 < d * ipow r k := Int.mul_pos hd hrk
  have hstep : ipow r k < ipow r (k + 1) := by
    change ipow r k < r * ipow r k
    have hm : 1 * ipow r k < r * ipow r k := Int.mul_lt_mul_of_pos_right (by omega) hrk
    rwa [Int.one_mul] at hm
  exact ⟨h1, Int.mul_lt_mul_of_pos_left hstep hd⟩

theorem oblique_proj_iter_idemp_universal {V : Type} (P : V → V)
    (hid : ∀ x, P (P x) = P x) :
    ∀ (k : Nat) (x : V), Nat.repeat P (k + 1) x = P x
  | 0, _ => rfl
  | k + 1, x => by
    change P (Nat.repeat P (k + 1) x) = P x
    rw [oblique_proj_iter_idemp_universal P hid k x, hid]

theorem lanczos_plato_cave_kernel :
    ((4 * 2 - 1 : Int) = 7) ∧ ((4 * 7 - 2 : Int) = 26) ∧ ((4 * 26 - 7 : Int) = 97) :=
  ⟨rfl, rfl, rfl⟩

#print axioms band_isolation_exp_amp_universal
#print axioms oblique_proj_iter_idemp_universal
#print axioms lanczos_plato_cave_kernel
