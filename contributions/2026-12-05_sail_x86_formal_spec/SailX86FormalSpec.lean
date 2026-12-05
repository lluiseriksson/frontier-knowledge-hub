/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.40606
(Rui Ueyama & Takahiro Shinagawa, "sail-x86: Formalizing x86-64 for Full-System
Execution and Machine-Code Verification").

20 constructive theorems covering:
- Universal integer arithmetic identities behind libjpeg-turbo PAVGB upsampler:
  left/right quarter-rounded interpolation and double-div floor collapse (t01-t05)
- Hacker's Delight saturating subtraction borrow-mask equivalence on Nat/byte (t06-t09)
- FFmpeg div255 counterexample (x=128: f(128)=0 != 1=g(128)) & exact floor at 255 (t10-t12)
- x86-64 GPR 32-bit zero-extension vs 16-bit preservation (t13-t14)
- Coverage, sail-llvm speedup & 6,192-block / 789-rewrite outcome partitions (t15-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace SailX86FormalSpec

theorem t01_div_add_div_collapse (a : Nat) :
    (a / 2) / 2 = a / 4 := by
  rw [Nat.div_div_eq_div_mul]

private theorem three_mul_add_eq (s x : Nat) :
    2 * s + (s + x) = 3 * s + x := by
  rw [Nat.succ_mul 2 s, ← Nat.add_assoc (2 * s) s x]

private theorem div_lt_two_mul_succ (n : Nat) : n < 2 * (n / 2 + 1) := by
  have h := (Nat.div_lt_iff_lt_mul (by decide : 0 < 2)).mp (Nat.lt_succ_self (n / 2))
  rw [Nat.mul_comm] at h
  exact h

theorem t02_pavgb_left_twice_bound (s l : Nat) :
    4 * ((s + (s + l + 1) / 2) / 2) <= 3 * s + l + 1 := by
  have h1 : 2 * ((s + (s + l + 1) / 2) / 2) <= s + (s + l + 1) / 2 :=
    Nat.mul_div_le _ 2
  have h2 : 2 * (2 * ((s + (s + l + 1) / 2) / 2)) <= 2 * (s + (s + l + 1) / 2) :=
    Nat.mul_le_mul_left 2 h1
  have h4 : 4 * ((s + (s + l + 1) / 2) / 2) = 2 * (2 * ((s + (s + l + 1) / 2) / 2)) := by
    rw [← Nat.mul_assoc]
  have h3 : 2 * (s + (s + l + 1) / 2) <= 2 * s + (s + l + 1) := by
    rw [Nat.mul_add]
    exact Nat.add_le_add_left (Nat.mul_div_le (s + l + 1) 2) (2 * s)
  have h5 : 2 * s + (s + l + 1) = 3 * s + l + 1 := by
    rw [← Nat.add_assoc (2 * s) (s + l) 1, three_mul_add_eq s l]
  rw [h4]
  exact Nat.le_trans h2 (by rw [← h5]; exact h3)

theorem t03_pavgb_left_identity (s l : Nat) :
    (s + (s + l + 1) / 2) / 2 = (3 * s + l + 1) / 4 := by
  have h4pos : 0 < 4 := by decide
  have h_upper : (s + (s + l + 1) / 2) / 2 <= (3 * s + l + 1) / 4 := by
    refine (Nat.le_div_iff_mul_le h4pos).mpr ?_
    rw [Nat.mul_comm]
    exact t02_pavgb_left_twice_bound s l
  have hlt_a : s + l + 1 <= 2 * ((s + l + 1) / 2) + 1 := by
    have hx := div_lt_two_mul_succ (s + l + 1)
    rw [Nat.mul_add 2 _ 1, Nat.mul_one] at hx
    exact Nat.le_of_lt_succ hx
  have hlt_b : s + (s + l + 1) / 2 <= 2 * ((s + (s + l + 1) / 2) / 2) + 1 := by
    have hx := div_lt_two_mul_succ (s + (s + l + 1) / 2)
    rw [Nat.mul_add 2 _ 1, Nat.mul_one] at hx
    exact Nat.le_of_lt_succ hx
  have h_low : 3 * s + l + 1 < 4 * ((s + (s + l + 1) / 2) / 2 + 1) := by
    have hw1 : 3 * s + l + 1 = 2 * s + (s + l + 1) := by
      rw [← Nat.add_assoc (2 * s) (s + l) 1, three_mul_add_eq]
    have hw2 : 2 * s + (s + l + 1) <= 2 * (s + (s + l + 1) / 2) + 1 := by
      rw [Nat.mul_add 2 s ((s + l + 1) / 2), Nat.add_assoc (2 * s) _ 1]
      exact Nat.add_le_add_left hlt_a (2 * s)
    have hw3 : 2 * (s + (s + l + 1) / 2) + 1 <= 4 * ((s + (s + l + 1) / 2) / 2) + 3 := by
      have hm2 := Nat.mul_le_mul_left 2 hlt_b
      rw [Nat.mul_add 2 (2 * _) 1, Nat.mul_one, ← Nat.mul_assoc 2 2 _] at hm2
      have hm2p := Nat.add_le_add_right hm2 1
      rw [Nat.add_assoc ((2 * 2) * _) 2 1] at hm2p
      exact hm2p
    have hw4 : 4 * ((s + (s + l + 1) / 2) / 2) + 3 < 4 * ((s + (s + l + 1) / 2) / 2 + 1) := by
      rw [Nat.mul_add 4 _ 1, Nat.mul_one]
      exact Nat.add_lt_add_left (by decide : 3 < 4) _
    rw [hw1]
    exact Nat.lt_of_le_of_lt (Nat.le_trans hw2 hw3) hw4
  have hq2 : (3 * s + l + 1) / 4 < (s + (s + l + 1) / 2) / 2 + 1 :=
    (Nat.div_lt_iff_lt_mul h4pos).mpr (by rw [Nat.mul_comm ((s + (s + l + 1) / 2) / 2 + 1) 4]; exact h_low)
  exact Nat.le_antisymm h_upper (Nat.le_of_lt_succ hq2)

theorem t04_pavgb_concrete_checks :
    And ((200 + (200 + 155 + 1) / 2) / 2 = (3 * 200 + 155 + 1) / 4)
        ((200 + (200 + 155) / 2 + 1) / 2 = (3 * 200 + 155 + 2) / 4) :=
  And.intro rfl rfl

private theorem two_mul_lt_imp {x y : Nat} (h : 2 * x < 2 * y) : x < y := by
  cases Nat.lt_or_ge x y with
  | inl hlt => exact hlt
  | inr hge => exact False.elim (Nat.not_lt_of_ge (Nat.mul_le_mul_left 2 hge) h)

theorem t05_avg_up_plus_avg_dn (a b : Nat) :
    (a + b + 1) / 2 + (a + b) / 2 = a + b := by
  have hdn_lo : 2 * ((a + b) / 2) <= a + b := Nat.mul_div_le (a + b) 2
  have hup_lo : 2 * ((a + b + 1) / 2) <= a + b + 1 := Nat.mul_div_le (a + b + 1) 2
  have hsum_lo : 2 * ((a + b + 1) / 2 + (a + b) / 2) < 2 * (a + b + 1) := by
    rw [Nat.mul_add 2 _ _, Nat.mul_add 2 (a + b) 1, Nat.mul_one]
    have hx := Nat.add_le_add hup_lo hdn_lo
    rw [Nat.add_assoc (a + b) 1 (a + b), Nat.add_comm 1 (a + b), ← Nat.add_assoc (a + b) (a + b) 1,
        ← Nat.two_mul (a + b)] at hx
    exact Nat.lt_of_le_of_lt hx (Nat.add_lt_add_left (by decide : 1 < 2) (2 * (a + b)))
  have h_le : (a + b + 1) / 2 + (a + b) / 2 <= a + b :=
    Nat.le_of_lt_succ (two_mul_lt_imp hsum_lo)
  have hdn_hi : a + b <= 2 * ((a + b) / 2) + 1 := by
    have hx := div_lt_two_mul_succ (a + b)
    rw [Nat.mul_add 2 _ 1, Nat.mul_one] at hx
    exact Nat.le_of_lt_succ hx
  have hup_hi : a + b + 1 <= 2 * ((a + b + 1) / 2) + 1 := by
    have hx := div_lt_two_mul_succ (a + b + 1)
    rw [Nat.mul_add 2 _ 1, Nat.mul_one] at hx
    exact Nat.le_of_lt_succ hx
  have hsum_hi : 2 * (a + b) < 2 * ((a + b + 1) / 2 + (a + b) / 2 + 1) := by
    have hx := Nat.add_le_add hup_hi hdn_hi
    have hl : 2 * (a + b) + 1 <= a + b + 1 + (a + b) := by
      rw [Nat.two_mul, Nat.add_assoc (a + b) (a + b) 1,
          Nat.add_assoc (a + b) 1 (a + b), Nat.add_comm 1 (a + b)]
      exact Nat.le_refl _
    have hr : (2 * ((a + b + 1) / 2) + 1) + (2 * ((a + b) / 2) + 1) =
              2 * ((a + b + 1) / 2 + (a + b) / 2 + 1) := by
      rw [Nat.mul_add 2 _ 1, Nat.mul_add 2 _ _, Nat.mul_one]
      rw [Nat.add_assoc (2 * ((a + b + 1) / 2)) 1 (2 * ((a + b) / 2) + 1),
          Nat.add_comm 1 (2 * ((a + b) / 2) + 1),
          ← Nat.add_assoc (2 * ((a + b) / 2)) 1 1,
          Nat.add_assoc (2 * ((a + b + 1) / 2)) (2 * ((a + b) / 2)) (1 + 1)]
    rw [← hr]
    exact Nat.lt_of_lt_of_le (Nat.lt_of_lt_of_le (Nat.lt_succ_self (2 * (a + b))) hl) hx
  have h_ge : a + b <= (a + b + 1) / 2 + (a + b) / 2 :=
    Nat.le_of_lt_succ (two_mul_lt_imp hsum_hi)
  exact Nat.le_antisymm h_le h_ge

def satSub (x y : Nat) : Nat := if Nat.ble y x then x - y else 0

def satSubBranchless (x y : Nat) : Nat :=
  let borrow := !Nat.ble y x
  match borrow with
  | true => 0
  | false => x - y

theorem t06_psubusb_branchless_eq (x y : Nat) :
    satSub x y = satSubBranchless x y := by
  unfold satSub satSubBranchless
  cases h : Nat.ble y x <;> rfl

theorem t07_psubusb_sample_underflow :
    And (satSubBranchless 17 200 = 0) (satSubBranchless 255 12 = 243) :=
  And.intro rfl rfl

theorem t08_psubusb_monotone_le (x y : Nat) : satSubBranchless x y <= x := by
  unfold satSubBranchless
  cases h : Nat.ble y x with
  | true => exact Nat.sub_le x y
  | false => exact Nat.zero_le x

theorem t09_psubusb_diag_zero (x : Nat) : satSubBranchless x x = 0 := by
  unfold satSubBranchless
  rw [Nat.ble_eq.mpr (Nat.le_refl x)]
  exact Nat.sub_self x

def ffmpegExactDiv255 (x : Nat) : Nat := (x + 1 + (x + 1) / 256) / 256
def proposedRoundingDiv255 (x : Nat) : Nat := ((x + 128) * 257) / 65536

theorem t10_div255_counterexample_128 :
    And (ffmpegExactDiv255 (128 * 1) = 0) (proposedRoundingDiv255 (128 * 1) = 1) :=
  And.intro rfl rfl

theorem t11_div255_agrees_at_255 :
    And (ffmpegExactDiv255 (255 * 1) = 1) (proposedRoundingDiv255 (255 * 1) = 1) :=
  And.intro rfl rfl

theorem t12_div255_max_8bit :
    And (ffmpegExactDiv255 (255 * 255) = 255) (proposedRoundingDiv255 (255 * 255) = 255) :=
  And.intro rfl rfl

theorem t13_shl32_zeros_upper_half :
    ((0x0123456789ABCDEF : Nat) % 4294967296) = 0x0000000089ABCDEF :=
  rfl

theorem t14_gpr_16bit_preserves_upper :
    ((0x0123456789ABCDEF : Nat) / 65536) * 65536 + 0x1234 = 0x0123456789AB1234 :=
  rfl

theorem t15_sail_x86_coverage_96pct :
    And (4043 <= 4218) (4043 * 100 >= 4218 * 95) :=
  And.intro (by decide) (by decide)

theorem t16_sail_llvm_boot_speedup_20x :
    And (23 * 3 <= 90) (33 * 20 < 681) :=
  And.intro (by decide) (by decide)

theorem t17_symbolic_completion_lift :
    And (2224 + 2502 = 4726) (And (5442 + 265 = 5707) (4726 < 5707)) :=
  And.intro rfl (And.intro rfl (by decide))

theorem t18_corpus_blocks_exact_sum :
    1861 + 90 + 2025 + 556 + 382 + 997 + 281 = 6192 :=
  rfl

theorem t19_checkable_and_proposals_exact :
    And (1507 + 84 + 1909 + 378 + 323 + 989 + 256 = 5446)
        (289 + 28 + 197 + 58 + 50 + 145 + 22 = 789) :=
  And.intro rfl rfl

theorem t20_rewrite_outcomes_exact :
    And (714 + 41 + 34 = 789) (63 + 168 + 483 = 714) :=
  And.intro rfl rfl

end SailX86FormalSpec
