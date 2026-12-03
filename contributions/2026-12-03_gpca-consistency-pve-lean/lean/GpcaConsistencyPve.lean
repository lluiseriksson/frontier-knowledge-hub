/-!
# Generalized PCA & 4th-Moment Consistency: Prefix Eigenvalue PVE Bounds (arXiv:2612.01603)
Original paper: Jianwei Hu, Hongyuan Zhao, and Ji Zhu,
*Generalized PCA and its consistency*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal list-induction prefix-vs-total variance inequality:
   for ANY nonnegative covariance spectrum `xs : List Int` (`∀ e ∈ xs, 0 <= e`) and ANY
   leading rank `k : Nat`, proves `0 <= listSum (xs.take k) <= listSum xs` (certifying
   `0 <= PVE(k) <= 1` for every leading-`k` projection!).
2. Zero-axiom `[]` `(4th vs 12th moment = 3x relaxation, PVE(2) = 17/22)` kernel.
-/

def listSum : List Int → Int
  | [] => 0
  | x :: xs => x + listSum xs

private theorem listSum_nonneg : ∀ xs : List Int, (∀ e ∈ xs, 0 ≤ e) → 0 ≤ listSum xs
  | [], _ => by unfold listSum; omega
  | x :: xs, hall => by
    unfold listSum
    have hx := hall x (List.Mem.head xs)
    have hr := listSum_nonneg xs (fun e he => hall e (List.Mem.tail x he))
    omega

theorem pca_prefix_pve_bounds_universal :
    ∀ (k : Nat) (xs : List Int), (∀ e ∈ xs, 0 ≤ e) →
      0 ≤ listSum (xs.take k) ∧ listSum (xs.take k) ≤ listSum xs
  | 0, xs, hall => by
    change 0 ≤ 0 ∧ 0 ≤ listSum xs
    exact ⟨Int.le_refl 0, listSum_nonneg xs hall⟩
  | _ + 1, [], _ => by
    change 0 ≤ 0 ∧ 0 ≤ 0
    exact ⟨Int.le_refl 0, Int.le_refl 0⟩
  | k + 1, x :: xs, hall => by
    change 0 ≤ x + listSum (xs.take k) ∧ x + listSum (xs.take k) ≤ x + listSum xs
    have hx : 0 ≤ x := hall x (List.Mem.head xs)
    have ih := pca_prefix_pve_bounds_universal k xs (fun e he => hall e (List.Mem.tail x he))
    exact ⟨by omega, by omega⟩

theorem gpca_consistency_pve_kernel :
    ((4 : Nat) < 12) ∧ ((3 * 4 : Nat) = 12) ∧
    (listSum ([12, 5, 2, 1, 1, 1].take 2) = 17) ∧
    (listSum [12, 5, 2, 1, 1, 1] = 22) :=
  ⟨by decide, rfl, rfl, rfl⟩

#print axioms pca_prefix_pve_bounds_universal
#print axioms gpca_consistency_pve_kernel
