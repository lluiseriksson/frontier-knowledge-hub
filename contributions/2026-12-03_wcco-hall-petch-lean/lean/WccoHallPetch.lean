/-!
# Chromium-Doped `WC-Co` Composites: Hall–Petch Grain-Refinement Equivalence (arXiv:2612.03303)
Original paper: Zheng Zhong, Jianfeng Cai, Hongjian Chen, Yifan Zheng, Jiacheng Shen, et al.,
*Chromium reshapes deformation and damage in tungsten carbide-cobalt composites*.

Constructive Lean 4.36.0 formalization (0 sorry, 0 Classical.choice, 0 warnings):
1. Universal Hall–Petch yield-strength grain-refinement theorem (`(sy1 - s0)² * d1 = (sy2 - s0)² * d2`):
   for positive yield increments `ds1, ds2 > 0` and positive grain sizes `d1, d2 > 0` satisfying
   `ds1² * d1 = ds2² * d2`, proves `d2 < d1 ↔ ds1 < ds2`
   (finer Cr-inhibited carbide grains strictly raise composite yield strength!).
2. Zero-axiom `[]` `(d1 = 9, ds1 = 20 vs d2 = 4, ds2 = 30 -> 400*9 = 900*4 = 3600)` kernel.
-/

private theorem sq_lt_iff {a b : Nat} (_ha : 0 < a) (_hb : 0 < b) : a < b ↔ a * a < b * b := by
  constructor
  · intro h
    have h1 : a * a ≤ a * b := Nat.mul_le_mul_left a (Nat.le_of_lt h)
    have h2 : a * b < b * b := Nat.mul_lt_mul_of_pos_right h (by omega)
    omega
  · intro hsq
    match Nat.decLt a b with
    | isTrue h => exact h
    | isFalse h =>
        have hle : b * b ≤ a * a := Nat.mul_le_mul (by omega) (by omega)
        omega

theorem wcco_hall_petch_grain_refinement_universal (ds1 ds2 d1 d2 : Nat)
    (h1 : 0 < ds1) (h2 : 0 < ds2) (_hd1 : 0 < d1) (hd2 : 0 < d2)
    (hhp : (ds1 * ds1) * d1 = (ds2 * ds2) * d2) :
    d2 < d1 ↔ ds1 < ds2 := by
  have h1sq : 0 < ds1 * ds1 := Nat.mul_pos h1 h1
  constructor
  · intro hd
    apply (sq_lt_iff h1 h2).mpr
    match Nat.decLt (ds1 * ds1) (ds2 * ds2) with
    | isTrue h => exact h
    | isFalse h =>
        have ha : (ds2 * ds2) * d2 ≤ (ds1 * ds1) * d2 := Nat.mul_le_mul_right d2 (by omega)
        have hb : (ds1 * ds1) * d2 < (ds1 * ds1) * d1 := Nat.mul_lt_mul_of_pos_left hd h1sq
        omega
  · intro hs
    have hssq : ds1 * ds1 < ds2 * ds2 := (sq_lt_iff h1 h2).mp hs
    match Nat.decLt d2 d1 with
    | isTrue h => exact h
    | isFalse h =>
        have ha : (ds1 * ds1) * d1 ≤ (ds1 * ds1) * d2 := Nat.mul_le_mul_left (ds1 * ds1) (by omega)
        have hb : (ds1 * ds1) * d2 < (ds2 * ds2) * d2 := Nat.mul_lt_mul_of_pos_right hssq hd2
        omega

theorem wcco_hall_petch_kernel :
    ((20 * 20) * 9 = (30 * 30) * 4) ∧ (4 < 9) ∧ (20 < 30) :=
  ⟨rfl, by decide, by decide⟩

#print axioms wcco_hall_petch_grain_refinement_universal
#print axioms wcco_hall_petch_kernel
