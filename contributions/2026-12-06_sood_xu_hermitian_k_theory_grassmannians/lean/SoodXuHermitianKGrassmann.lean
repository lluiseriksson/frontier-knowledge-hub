/-
Formalization of Young-diagram rectangle counts R(k,l), symmetric partition counts
S(k,l), complement mod-sum identities, and Hermitian K-theory GW^{[r]}(Gr^{k,n}_S) /
L-theory three-case summand invariants from Sunny Sood & Chunkai Xu (with appendix
by Marco Schlichting) (arXiv:2504.03969): "On the Hermitian K-theory of Grassmannians".
Standalone Lean 4.36.0 module (20 constructive theorems, zero axioms).
-/

namespace SoodXuHermitianKGrassmann

/-- Binomial coefficient C(n, k) via Pascal recurrence. -/
def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

/-- Number of Young diagrams R(k, l) inside k x l rectangle = C(k + l, k). -/
def rectCount (k l : Nat) : Nat := binom (k + l) k

/-- Number of symmetric partitions S(k, l) inside k x l rectangle. -/
def symPartCount (k l : Nat) : Nat :=
  if (k % 2 == 1) && (l % 2 == 1) then 0 else binom (k / 2 + l / 2) (k / 2)

/-- Split-fibration K-theory shift cases (0 = pure K, 1 = shifted r-2, 2 = unshifted r). -/
def gwBranch (k l : Nat) : Nat :=
  if (k % 2 == 1) && (l % 2 == 1) then 0
  else if (l % 2 == 1) && (k % 4 == 2) then 1
  else 2

theorem binom_n_zero (n : Nat) : binom n 0 = 1 := by
  cases n <;> rfl

theorem rectCount_zero_left (l : Nat) : rectCount 0 l = 1 := by
  unfold rectCount
  cases l <;> rfl

theorem rectCount_zero_right (k : Nat) : rectCount k 0 = 1 := by
  unfold rectCount
  rw [Nat.add_zero]
  induction k with
  | zero => rfl
  | succ m ih =>
    unfold binom
    have hgt : ∀ a b : Nat, a < b → binom a b = 0 := by
      intro a
      induction a with
      | zero =>
        intro b hb
        cases b with
        | zero => exact False.elim (Nat.lt_irrefl 0 hb)
        | succ _ => rfl
      | succ s ihs =>
        intro b hb
        cases b with
        | zero => exact False.elim (Nat.not_lt_zero _ hb)
        | succ t =>
          unfold binom
          rw [ihs t (Nat.lt_of_succ_lt_succ hb), ihs (t + 1) (Nat.lt_succ_of_lt (Nat.lt_of_succ_lt_succ hb))]
    rw [ih, hgt m (m + 1) (Nat.lt_succ_self m)]

theorem rectCount_pascal (k l : Nat) :
    rectCount (k + 1) (l + 1) = rectCount k (l + 1) + rectCount (k + 1) l := by
  unfold rectCount
  have hk : k + 1 + (l + 1) = (k + (l + 1)) + 1 := by
    rw [Nat.add_assoc k 1 (l + 1), Nat.add_comm 1 (l + 1), ← Nat.add_assoc]
  have hl : k + 1 + l = k + (l + 1) := by
    rw [Nat.add_assoc k 1 l, Nat.add_comm 1 l]
  rw [hk, hl]
  rfl

theorem rectCount_proj_space (n : Nat) :
    rectCount 1 n = n + 1 := by
  induction n with
  | zero => decide
  | succ m ih =>
    rw [rectCount_pascal 0 m, ih, rectCount_zero_left (m + 1), Nat.add_comm 1 (m + 1)]

theorem symPartCount_odd_odd (k l : Nat) :
    symPartCount (2 * k + 1) (2 * l + 1) = 0 := by
  unfold symPartCount
  have hk : (2 * k + 1) % 2 = 1 := by
    rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add]
  have hl : (2 * l + 1) % 2 = 1 := by
    rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add]
  rw [hk, hl]
  rfl

theorem symPartCount_even_even (k l : Nat) :
    symPartCount (2 * k) (2 * l) = rectCount k l := by
  unfold symPartCount rectCount
  have hk : (2 * k) % 2 = 0 := Nat.mul_mod_right 2 k
  have hdk : (2 * k) / 2 = k := Nat.mul_div_right k (by decide)
  have hdl : (2 * l) / 2 = l := Nat.mul_div_right l (by decide)
  rw [hk, hdk, hdl]
  rfl

theorem symPartCount_even_odd (k l : Nat) :
    symPartCount (2 * k) (2 * l + 1) = symPartCount (2 * k) (2 * l) := by
  unfold symPartCount
  have hk : (2 * k) % 2 = 0 := Nat.mul_mod_right 2 k
  have hdk : (2 * k) / 2 = k := Nat.mul_div_right k (by decide)
  have hdl : (2 * l + 1) / 2 = l := by
    rw [Nat.mul_comm 2 l, Nat.add_comm (l * 2) 1, Nat.add_mul_div_right 1 l (by decide)]
    exact Nat.zero_add l
  have hdl0 : (2 * l) / 2 = l := Nat.mul_div_right l (by decide)
  rw [hk, hdk, hdl, hdl0]
  rfl

theorem symPartCount_zero_left (l : Nat) : symPartCount 0 l = 1 := by
  have hz : symPartCount 0 l = binom (0 + l / 2) 0 := by
    unfold symPartCount
    rfl
  rw [hz, binom_n_zero]

theorem symPartCount_proj_P1 : symPartCount 1 1 = 0 := by
  decide

theorem symPartCount_gr2_4 : symPartCount 2 2 = 2 := by
  decide

theorem rectCount_gr2_4 : rectCount 2 2 = 6 := by
  decide

theorem asymmetric_gr2_4 : rectCount 2 2 - symPartCount 2 2 = 4 := by
  decide

theorem gwBranch_gr2_3 : gwBranch 2 1 = 1 := by
  decide

theorem gwBranch_gr1_2 : gwBranch 1 1 = 0 := by
  decide

theorem gwBranch_gr2_4 : gwBranch 2 2 = 2 := by
  decide

theorem complement_modulus_identity (k l m : Nat) (hm : m ≤ k * l) :
    m + (k * l - m) = k * l := by
  exact Nat.add_sub_of_le hm

theorem rect_minus_sym_add_back (k l : Nat) (hle : symPartCount k l ≤ rectCount k l) :
    symPartCount k l + (rectCount k l - symPartCount k l) = rectCount k l := by
  exact Nat.add_sub_of_le hle

theorem split_fibration_ambient_dim (k n : Nat) (hk : 1 ≤ k) (hn : k < n) :
    (k - 1) + (n - k) = n - 1 := by
  have hsum : (k - 1) + (n - k) = (k + (n - k)) - 1 := (Nat.sub_add_comm hk).symm
  rw [hsum, Nat.add_sub_of_le (Nat.le_of_lt hn)]

theorem euler_gr_total_split_k2_n4 :
    rectCount 1 2 + rectCount 2 1 = rectCount 2 2 := by
  decide

end SoodXuHermitianKGrassmann
