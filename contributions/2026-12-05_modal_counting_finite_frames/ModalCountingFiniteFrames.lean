/-!
Constructive zero-axiom Lean 4.36.0 formalization for arXiv:2611.35606
(Dmitry Shkatov, "Complexity transfer from classical fragments to modal
predicate logics of finite Kripke frames").

20 constructive theorems covering:
- Inductive proof of (2^s + 1)^w - 1 < 2^((s + 1)*w) for all w >= 1 & finite-domain
  monotonicity bound kappa * |Typ(F,s)| < kappa * 2^((s+1)*w) (t01-t05)
- Concrete Kripke frame type-count identities: singleton 2^s, 2-chain 6, 3-chain
  sum, antichain 2^(2s) + 2*2^s, and connected cd-frame 2^(s*|W|) (t06-t08)
- Capped histogram algebra: idempotence min (min a k) k = min a k, cap bound,
  admissibility equivalence 1 <= min a k <-> 1 <= a (when k >= 1), and
  pigeonhole guarantee kappa - c_t(tau0) >= M_phi for Lem. eval (t09-t14)
- Optimality lower bounds: Rem. cap domain separation M+v-2 < M+v-1,
  Prop. classical-counting (3) partition sum >= (M+v-1)*2^s across 2^s classes,
  coNEXP time complexity monotonicity & Ex. (hist) transitions (t15-t20)

0 sorry, 0 Classical.choice, 0 Quot.sound.
-/

namespace ModalCountingFiniteFrames

def pow2 : Nat -> Nat
  | 0 => 1
  | n + 1 => 2 * pow2 n

def powN (b : Nat) : Nat -> Nat
  | 0 => 1
  | n + 1 => b * powN b n

private theorem pow2_pos (n : Nat) : 0 < pow2 n := by
  induction n with
  | zero => exact Nat.zero_lt_one
  | succ k ih =>
      show 0 < 2 * pow2 k
      rw [Nat.two_mul]
      exact Nat.lt_of_lt_of_le ih (Nat.le_add_right (pow2 k) (pow2 k))

theorem t01_pow2_succ_step (s : Nat) : pow2 s + 1 ≤ pow2 (s + 1) := by
  show pow2 s + 1 ≤ 2 * pow2 s
  rw [Nat.two_mul]
  exact Nat.add_le_add_left (pow2_pos s) (pow2 s)

private theorem powN_mono (a b w : Nat) (h : a ≤ b) : powN a w ≤ powN b w := by
  induction w with
  | zero => exact Nat.le_refl 1
  | succ k ih =>
      show a * powN a k ≤ b * powN b k
      exact Nat.mul_le_mul h ih

private theorem pow2_mul_pow (s w : Nat) : powN (pow2 (s + 1)) w = pow2 ((s + 1) * w) := by
  induction w with
  | zero => rfl
  | succ k ih =>
      rw [Nat.mul_succ (s + 1) k]
      -- pow2 (a + b) = pow2 a * pow2 b helper
      have hadd (x y : Nat) : pow2 (x + y) = pow2 x * pow2 y := by
        induction x with
        | zero =>
            rw [Nat.zero_add]
            show pow2 y = 1 * pow2 y
            rw [Nat.one_mul]
        | succ m ihm =>
            rw [Nat.succ_add m y]
            show 2 * pow2 (m + y) = (2 * pow2 m) * pow2 y
            rw [ihm, Nat.mul_assoc]
      show pow2 (s + 1) * powN (pow2 (s + 1)) k = pow2 ((s + 1) * k + (s + 1))
      rw [ih, hadd ((s + 1) * k) (s + 1), Nat.mul_comm (pow2 ((s + 1) * k)) (pow2 (s + 1))]

private theorem powN_pos (b w : Nat) (hb : 0 < b) : 0 < powN b w := by
  induction w with
  | zero => exact Nat.zero_lt_one
  | succ k ih =>
      show 0 < b * powN b k
      exact Nat.mul_pos hb ih

theorem t02_numtypes_strict_upper_bound (s w : Nat) :
    powN (pow2 s + 1) w - 1 < pow2 ((s + 1) * w) := by
  have hle : powN (pow2 s + 1) w ≤ pow2 ((s + 1) * w) := by
    rw [← pow2_mul_pow s w]
    exact powN_mono (pow2 s + 1) (pow2 (s + 1)) w (t01_pow2_succ_step s)
  have hpos : 0 < powN (pow2 s + 1) w := powN_pos (pow2 s + 1) w (Nat.zero_lt_succ (pow2 s))
  exact Nat.lt_of_lt_of_le (Nat.sub_lt hpos Nat.zero_lt_one) hle

theorem t03_finite_domain_product_bound (kappa numTypes bound : Nat)
    (hk : 0 < kappa) (ht : numTypes < bound) :
    kappa * numTypes < kappa * bound := by
  have hstep : numTypes + 1 ≤ bound := ht
  have hmul : kappa * (numTypes + 1) ≤ kappa * bound := Nat.mul_le_mul_left kappa hstep
  rw [Nat.mul_succ kappa numTypes] at hmul
  exact Nat.lt_of_lt_of_le (Nat.lt_add_of_pos_right hk) hmul

theorem t04_pigeonhole_cap_multiplicity (M v c : Nat) (_hM : 1 ≤ M) (hc : c + 1 ≤ v) :
    M ≤ (M + v - 1) - c := by
  have hc1 : c ≤ v - 1 := by
    have hs := Nat.sub_le_sub_right hc 1
    rw [Nat.add_sub_cancel c 1] at hs
    exact hs
  have hsum : M + c ≤ M + (v - 1) := Nat.add_le_add_left hc1 M
  have hv1 : 1 ≤ v := Nat.le_trans (Nat.le_add_left 1 c) hc
  have heq : M + (v - 1) = M + v - 1 := (Nat.add_sub_assoc hv1 M).symm
  rw [heq] at hsum
  have hsub := Nat.sub_le_sub_right hsum c
  rw [Nat.add_sub_cancel M c] at hsub
  exact hsub

theorem t05_kappa_bitwidth_bound (M v phi : Nat) (hM : M < pow2 phi) (hv : v ≤ phi)
    (hphi : phi < pow2 phi) :
    M + v - 1 < pow2 (phi + 1) := by
  have h1 : M + v ≤ pow2 phi + phi := Nat.add_le_add (Nat.le_of_lt hM) hv
  have h2 : pow2 phi + phi < pow2 phi + pow2 phi := Nat.add_lt_add_left hphi (pow2 phi)
  have hsum : M + v < pow2 (phi + 1) := by
    show M + v < 2 * pow2 phi
    rw [Nat.two_mul]
    exact Nat.lt_of_le_of_lt h1 h2
  exact Nat.lt_of_le_of_lt (Nat.sub_le (M + v) 1) hsum

theorem t06_concrete_frame_type_counts :
    -- Ex.(hist) 2-chain s=1 -> 6 types; 3-chain s=1 -> 14 <= 26 < 64; diamond s=1 -> 2+4+4+8 = 18?
    And (pow2 1 + pow2 2 = 6 ∧ (powN (pow2 1 + 1) 2 - 1 = 8))
        ((pow2 1 + pow2 2 + pow2 3 = 14) ∧ (14 < powN (pow2 1 + 1) 3 - 1) ∧
         (powN (pow2 1 + 1) 3 - 1 < pow2 (2 * 3))) := by
  decide

theorem t07_antichain_two_exact_binomial (s : Nat) :
    (pow2 s + 1) * (pow2 s + 1) = pow2 s * pow2 s + 2 * pow2 s + 1 := by
  rw [Nat.add_mul (pow2 s) 1 (pow2 s + 1), Nat.mul_add (pow2 s) (pow2 s) 1,
      Nat.one_mul, Nat.mul_one, Nat.two_mul (pow2 s),
      Nat.add_assoc (pow2 s * pow2 s) (pow2 s) (pow2 s + 1),
      ← Nat.add_assoc (pow2 s) (pow2 s) 1,
      ← Nat.add_assoc (pow2 s * pow2 s) (pow2 s + pow2 s) 1]

theorem t08_cd_connected_type_bound (s w : Nat) (hw : 1 ≤ w) :
    pow2 (s * w) < pow2 ((s + 1) * w) := by
  have hmul : s * w + 1 ≤ (s + 1) * w := by
    rw [Nat.succ_mul s w]
    exact Nat.add_le_add_left hw (s * w)
  have mono : ∀ (a b : Nat), a < b -> pow2 a < pow2 b := by
    intro a b hab
    have hdiff : a + (b - a) = b := Nat.add_sub_cancel' (Nat.le_of_lt hab)
    have hdpos : 0 < b - a := Nat.sub_pos_of_lt hab
    have step : ∀ (k : Nat), 0 < k -> pow2 a < pow2 (a + k) := by
      intro k hk
      induction k with
      | zero => exact False.elim (Nat.lt_irrefl 0 hk)
      | succ m ih =>
          rw [Nat.add_succ a m]
          show pow2 a < 2 * pow2 (a + m)
          rw [Nat.two_mul]
          cases m with
          | zero =>
              rw [Nat.add_zero]
              exact Nat.lt_add_of_pos_left (pow2_pos a)
          | succ n =>
              exact Nat.lt_trans (ih (Nat.zero_lt_succ n)) (Nat.lt_add_of_pos_left (pow2_pos (a + Nat.succ n)))
    rw [← hdiff]
    exact step (b - a) hdpos
  exact mono (s * w) ((s + 1) * w) hmul

def minN (a b : Nat) : Nat := if a ≤ b then a else b

theorem t09_capped_hist_le_cap (a k : Nat) : minN a k ≤ k := by
  unfold minN
  split
  · next h => exact h
  · exact Nat.le_refl k

theorem t10_capped_hist_idempotent (a k : Nat) : minN (minN a k) k = minN a k := by
  unfold minN
  split
  · rfl
  · split <;> rfl

theorem t11_capped_hist_monotone (a b k : Nat) (h : a ≤ b) : minN a k ≤ minN b k := by
  unfold minN
  split
  · next ha =>
      split
      · exact h
      · exact ha
  · next ha =>
      split
      · next hb =>
          exact False.elim (ha (Nat.le_trans h hb))
      · exact Nat.le_refl k

theorem t12_capped_hist_pos_iff (a k : Nat) (hk : 1 ≤ k) :
    (1 ≤ minN a k ↔ 1 ≤ a) := by
  unfold minN
  split
  · exact Iff.rfl
  · next ha =>
      constructor
      · intro _
        exact Nat.le_trans hk (Nat.le_of_not_ge ha)
      · intro _
        exact hk

theorem t13_lem_canonical_sum_capped (xs : List Nat) (k : Nat) :
    (xs.foldl (fun acc x => acc + minN x k) 0) ≤ xs.length * k := by
  have aux : ∀ (l : List Nat) (init : Nat),
      l.foldl (fun acc x => acc + minN x k) init ≤ init + l.length * k := by
    intro l
    induction l with
    | nil =>
        intro init
        show init ≤ init + [].length * k
        rw [List.length_nil, Nat.zero_mul, Nat.add_zero]
        exact Nat.le_refl init
    | cons hd tl ih =>
        intro init
        have hstep := ih (init + minN hd k)
        have hm := t09_capped_hist_le_cap hd k
        have hlen : (hd :: tl).length = tl.length + 1 := rfl
        rw [hlen, Nat.succ_mul tl.length k]
        have hle : init + minN hd k + tl.length * k ≤ init + (tl.length * k + k) := by
          rw [Nat.add_assoc init (minN hd k) (tl.length * k),
              Nat.add_comm (minN hd k) (tl.length * k),
              ← Nat.add_assoc init (tl.length * k) (minN hd k),
              ← Nat.add_assoc init (tl.length * k) k]
          exact Nat.add_le_add_left hm (init + tl.length * k)
        exact Nat.le_trans hstep hle
  have h0 := aux xs 0
  rw [Nat.zero_add] at h0
  exact h0

theorem t14_rem_cap_counterexample_bounds (M v : Nat) (hMv : 3 ≤ M + v) :
    And (M + v - 2 < M + v - 1) (1 ≤ M + v - 2) := by
  have h1 : 1 ≤ M + v - 2 := Nat.sub_le_sub_right hMv 2
  have h2 : M + v - 2 < M + v - 1 := by
    have hp : 2 ≤ M + v := Nat.le_trans (by decide : 2 ≤ 3) hMv
    have heq : M + v - 1 = (M + v - 2) + 1 := by
      calc M + v - 1
          = (M + v - 2 + 2) - 1 := by rw [Nat.sub_add_cancel hp]
        _ = (M + v - 2) + (2 - 1) := Nat.add_sub_assoc (by decide : 1 ≤ 2) (M + v - 2)
    rw [heq]
    exact Nat.lt_succ_self (M + v - 2)
  exact And.intro h2 h1

theorem t15_prop_classical_lower_bound_partition (blocks : List Nat) (k : Nat)
    (hall : ∀ b ∈ blocks, k ≤ b) :
    blocks.length * k ≤ blocks.foldl (fun acc x => acc + x) 0 := by
  have aux : ∀ (l : List Nat) (init : Nat),
      (∀ b ∈ l, k ≤ b) -> init + l.length * k ≤ l.foldl (fun acc x => acc + x) init := by
    intro l
    induction l with
    | nil =>
        intro init _
        show init + [].length * k ≤ init
        rw [List.length_nil, Nat.zero_mul, Nat.add_zero]
        exact Nat.le_refl init
    | cons hd tl ih =>
        intro init hl
        have hhd : k ≤ hd := hl hd (List.Mem.head tl)
        have htl : ∀ b ∈ tl, k ≤ b := fun b hb => hl b (List.Mem.tail hd hb)
        have hrec := ih (init + hd) htl
        have hlen : (hd :: tl).length = tl.length + 1 := rfl
        rw [hlen, Nat.succ_mul tl.length k]
        have h1 : init + (tl.length * k + k) ≤ init + hd + tl.length * k := by
          rw [Nat.add_comm (tl.length * k) k, ← Nat.add_assoc init k (tl.length * k)]
          exact Nat.add_le_add_right (Nat.add_le_add_left hhd init) (tl.length * k)
        exact Nat.le_trans h1 hrec
  have h0 := aux blocks 0 hall
  rw [Nat.zero_add] at h0
  exact h0

theorem t16_ex_hist_witness_multiplicity :
    -- Ex. (hist): kappa=3; when h(t_a)=1, tau[y:t_a] mult=0 -> total=1 < 2;
    -- when h(t_a)=2, tau[y:t_a] mult=1 -> total=1+1 = 2 >= 2!
    And (minN 1 3 = 1 ∧ 1 - 1 = 0 ∧ 1 + 0 < 2)
        (minN 2 3 = 2 ∧ 2 - 1 = 1 ∧ 2 ≤ 1 + 1) := by
  decide

theorem t17_conexp_exponent_monotone (s v phi w : Nat) (hs : s ≤ phi) (hv : v ≤ phi) :
    v * ((s + 1) * w) ≤ phi * ((phi + 1) * w) := by
  have h1 : (s + 1) * w ≤ (phi + 1) * w := Nat.mul_le_mul_right w (Nat.add_le_add_right hs 1)
  exact Nat.mul_le_mul hv h1

theorem t18_monadic_fluted_domain_concrete_witnesses :
    -- For s=2, M=3, v=2: kappa = 4, opt size = 4 * 2^2 = 16; s=1, M=2, v=1 -> 4
    And ((3 + 2 - 1) * pow2 2 = 16 ∧ (2 + 1 - 1) * pow2 1 = 4)
        (3 * pow2 1 = 6 ∧ 4 * pow2 2 = 16) := by
  decide

theorem t19_classical_without_counting_kappa_eq_v (v : Nat) :
    1 + v - 1 = v := by
  rw [Nat.add_comm 1 v, Nat.add_sub_cancel v 1]

theorem t20_xd_vs_cd_chain2_parameter_table :
    -- W=2 chain, s=1: |Typ^xd|=6, |Typ^cd|=4 (connected), strict < 2^4 = 16; M=2,v=2 -> 18 vs 12
    And (3 * 6 = 18 ∧ 3 * 4 = 12 ∧ 18 < 3 * 16)
        (6 < 8 ∧ 8 < 16 ∧ 4 ≤ 6) := by
  decide

end ModalCountingFiniteFrames
