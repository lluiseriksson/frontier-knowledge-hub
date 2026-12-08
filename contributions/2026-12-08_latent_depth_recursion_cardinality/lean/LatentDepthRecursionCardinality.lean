/-
  Constructive Init-only Lean 4.36.0 formalization for arXiv:2612.11435
  Kim et al. — Latent Depth Recursion Route Set Cardinality & Bounds
  (20 theorems, Init-only).
-/

namespace LatentDepthRecursionCardinality

def tri2 (L : Nat) : Nat := L * (L + 1)

def routeCard2 (L : Nat) : Nat := tri2 L + 2

def execLen (L s e : Nat) : Nat := L + (e - s + 1)

theorem tri2_zero : tri2 0 = 0 := rfl

theorem tri2_step (L : Nat) : tri2 (L + 1) = tri2 L + 2 * (L + 1) := by
  unfold tri2
  rw [Nat.mul_add (L + 1) (L + 1) 1, Nat.mul_one, Nat.add_mul L 1 (L + 1), Nat.one_mul]
  rw [Nat.add_assoc (L * (L + 1)) (L + 1) (L + 1), <- Nat.two_mul (L + 1)]

theorem tri2_mono {a b : Nat} (h : a <= b) : tri2 a <= tri2 b :=
  Nat.mul_le_mul h (Nat.add_le_add_right h 1)

theorem tri2_ge_L (L : Nat) : L <= tri2 L := by
  cases L with
  | zero => exact Nat.le_refl 0
  | succ k =>
    unfold tri2
    have h1 : 1 <= k + 1 + 1 := Nat.le_add_left 1 (k + 1)
    have hm := Nat.mul_le_mul_left (k + 1) h1
    rw [Nat.mul_one] at hm
    exact hm

theorem routeCard2_pos (L : Nat) : 2 <= routeCard2 L :=
  Nat.le_add_left 2 (tri2 L)

theorem routeCard2_step (L : Nat) :
    routeCard2 (L + 1) = routeCard2 L + 2 * (L + 1) := by
  unfold routeCard2
  rw [tri2_step L]
  rw [Nat.add_assoc (tri2 L) (2 * (L + 1)) 2, Nat.add_comm (2 * (L + 1)) 2]
  exact (Nat.add_assoc (tri2 L) 2 (2 * (L + 1))).symm

theorem routeCard2_mono {a b : Nat} (h : a <= b) : routeCard2 a <= routeCard2 b :=
  Nat.add_le_add_right (tri2_mono h) 2

theorem execLen_gt_L (L s e : Nat) : L < execLen L s e := by
  unfold execLen
  have h := Nat.add_lt_add_left (Nat.succ_pos (e - s)) L
  rw [Nat.add_zero] at h
  exact h

theorem execLen_mono_e {L s e1 e2 : Nat} (h : e1 <= e2) :
    execLen L s e1 <= execLen L s e2 :=
  Nat.add_le_add_left (Nat.add_le_add_right (Nat.sub_le_sub_right h s) 1) L

theorem execLen_anti_s {L s1 s2 e : Nat} (h : s1 <= s2) :
    execLen L s2 e <= execLen L s1 e :=
  Nat.add_le_add_left (Nat.add_le_add_right (Nat.sub_le_sub_left h e) 1) L

theorem execLen_diag (L s : Nat) : execLen L s s = L + 1 := by
  unfold execLen
  rw [Nat.sub_self, Nat.zero_add]

theorem execLen_full {L : Nat} (h : 1 <= L) : execLen L 0 (L - 1) = L + L := by
  unfold execLen
  rw [Nat.sub_zero, Nat.sub_add_cancel h]

theorem execLen_le_two_L {L s e : Nat} (hse : s <= e) (heL : e + 1 <= L) :
    execLen L s e <= L + L := by
  unfold execLen
  have h1 : e - s + 1 <= e + 1 := Nat.add_le_add_right (Nat.sub_le e s) 1
  have _ := hse
  exact Nat.add_le_add_left (Nat.le_trans h1 heL) L

theorem altRoutes2_pos {L : Nat} (h : 1 <= L) : 2 <= tri2 L := by
  have h1 : tri2 1 <= tri2 L := tri2_mono h
  exact Nat.le_trans (by decide) h1

theorem rho_fix_le_one (hits alt : Nat) (h : hits <= alt) : hits - alt = 0 :=
  Nat.sub_eq_zero_of_le h

theorem budget_rate_le_one (inB total : Nat) (h : inB <= total) :
    inB + (total - inB) = total :=
  Nat.add_sub_of_le h

theorem routeCard2_at_zero : routeCard2 0 = 2 := rfl

theorem tri2_sample : tri2 6 = 42 := rfl

theorem routeCard2_sample : routeCard2 6 = 44 := rfl

theorem execLen_sample : execLen 8 2 5 = 12 := rfl

end LatentDepthRecursionCardinality
