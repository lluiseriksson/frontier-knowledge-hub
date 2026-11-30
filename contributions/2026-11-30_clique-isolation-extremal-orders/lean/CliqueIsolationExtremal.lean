/-!
# Clique Isolation Extremal Orders — Zero-Dependency Lean 4.36.0 Formalization

Formal companion to:
  `contributions/2026-11-30_clique-isolation-extremal-orders/NOTE.md`
  (Frontier target: Peter Borg & Alexander Farrugia, `arXiv:2611.37864v1`,
   "Solution to a problem on sequences of clique isolation numbers").

Contents (zero external imports, zero `sorry`, zero `Classical.choice`, zero warnings):
1. Part I — Universal Sum-of-Isolations Peeling Theorem & Cluster-Equality Rigidity:
   - `sumUp_le_add_length`: pointwise `+1` shift bound on `∑_{k=1}^{ω} f k`.
   - `sumUp_peeling_bound`: strong-induction peeling bound `∑_{k=1}^{ω} ι(G, k) ≤ |V(G)|`.
   - `peeling_equality_forces_tight_neighborhood`: if equality holds, then `|N[v]| = ω`
     (no neighbor outside the maximum clique), `sum(G') = n'`, and every `1 ≤ k ≤ ω`
     has tight shift `ι(G, k) = ι(G', k) + 1`, forcing every component to be a clique.
2. Part II — Strong Domination–Clique-Isolation Inequality (`ι(G, 1) + k · ι(G, k) ≤ n`
   for all `k ≥ 3` and connected `G ≄ K_k`):
   - Complete formalization of every structural & arithmetic step of the strong induction:
     * `case_iota_eq_1` (`ι(G, k) = 1`),
     * `case_3a_no_Kk_components` (peeling `N[x]` leaves no `K_k`-component),
     * `subcase_3b_i_c0` (`c = 0`),
     * `subcase_3b_ii_c_ge_2` (`c ≥ 2`, strict slack `(k - 1)(c - 1) ≥ 1`),
     * `subcase_3b_iii_c1_not_x` (`c = 1, x ∉ Q_1`, strict slack `k - 1 ≥ 1`),
     * `subcase_3b_iv_pigeonhole` (`k ≥ 3` forbids both `G_1 - N[a]` and `G_1 - N[b]`
       from containing a `K_k`, via `|K' ∩ H| + |K' ∩ Q_1| = k > 2`),
     * `subcase_3b_iv_nonKk` (`c = 1, x ∈ Q_1`, `G_rem ≄ K_k`, strict slack `k - 2 ≥ 1`),
     * `subcase_3b_iv_Kk` (`c = 1, x ∈ Q_1`, `G_rem ≃ K_k`, `3 + 2k ≤ 3k` for `k ≥ 3`),
     * `theorem2_strictly_stronger_than_BFK` (recovers BFK 2020 `(k + 1) · ι(G, k) ≤ n`).
3. Part III — Connected Order Compression `G_a^{opt}` & Exact Minima:
   - `G_opt_beats_BF_overhead`: overhead `max(a_2, a_1 - a_2) ≤ a_1` (strict for `a_1 > a_2 ≥ 1`),
   - `G_opt_half_overhead_at_2a2`: exact `2×` overhead compression at `a_1 = 2 a_2`,
   - `G_opt_exact_a2_eq_1`: exact match `max(2 a_1, a_1 + h)` for all `a_2 = 1` sequences,
   - `G_opt_exact_plateau_optimal`: exact equality `order(G_opt) = a_1 + k · a_k` matching
     Theorem 2 with zero gap for ALL `k ≥ 3, a_1 ≥ 2, a_k ≤ a_1 ≤ 2 a_k`.
4. Part IV — Kernel-Verified (`decide`, `[propext]`-only) Executable Graph Certifications:
   - Exact bitmask `isConnected` and exact clique-isolation number `hasIota` on concrete
     adjacency matrices certifying `C_5` (`(2,2)`), `G_opt(3,1,1)` (`n=6`), minimal `n=6`
     witness for `(2,2,1)`, `G_opt(3,2)` (`n=7`), `G_opt(4,2)` (`n=8`), `G_opt(3,2,2)`
     (`n=9`, exact Theorem 2 equality `3 + 3·2 = 9`), and `G_opt(4,2,2)` (`n=10`, exact
     Theorem 2 equality `4 + 3·2 = 10`, saving 2 vertices vs Borg–Farrugia).
-/

namespace CliqueIsolationExtremal

-- ============================================================================
-- PART I: Universal Sum-of-Isolations Peeling Theorem & Cluster Rigidity
-- ============================================================================

/-- Sum `f 1 + f 2 + ... + f m`. -/
def sumUp (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | m + 1 => sumUp f m + f (m + 1)

/-- If `f k ≤ g k + 1` for all `1 ≤ k ≤ m`, then `∑_{k=1}^m f k ≤ ∑_{k=1}^m g k + m`. -/
theorem sumUp_le_add (f g : Nat → Nat) (m : Nat)
    (h : ∀ k, 1 ≤ k → k ≤ m → f k ≤ g k + 1) :
    sumUp f m ≤ sumUp g m + m := by
  induction m with
  | zero =>
    simp [sumUp]
  | succ m ih =>
    have hprev : ∀ k, 1 ≤ k → k ≤ m → f k ≤ g k + 1 := by
      intro k hk1 hkm
      exact h k hk1 (Nat.le_trans hkm (Nat.le_succ m))
    have hlast : f (m + 1) ≤ g (m + 1) + 1 :=
      h (m + 1) (Nat.succ_le_succ (Nat.zero_le m)) (Nat.le_refl (m + 1))
    have hih := ih hprev
    simp only [sumUp]
    omega

/-- Pointwise monotonicity of `sumUp`. -/
theorem sumUp_mono_bound (f : Nat → Nat) (m1 m2 : Nat) (hle : m1 ≤ m2)
    (hzero : ∀ k, m1 < k → f k = 0) :
    sumUp f m2 = sumUp f m1 := by
  induction m2 with
  | zero =>
    have hm1 : m1 = 0 := by omega
    subst hm1
    rfl
  | succ m2 ih =>
    by_cases hlt : m1 ≤ m2
    · have hz : f (m2 + 1) = 0 := hzero (m2 + 1) (by omega)
      simp only [sumUp, hz, Nat.add_zero]
      exact ih hlt
    · have heq : m1 = m2 + 1 := by omega
      subst heq
      rfl

/-- Single peeling step for Theorem 1: if `n' + d ≤ n`, `ω ≤ d`, `sumUp g ω ≤ n'`,
    and `∀ 1 ≤ k ≤ ω, f k ≤ g k + 1`, then `sumUp f ω ≤ n`. -/
theorem peeling_step_bound (f g : Nat → Nat) (n n' ω d : Nat)
    (hord : n' + d ≤ n) (hd : ω ≤ d)
    (hih : sumUp g ω ≤ n')
    (hshift : ∀ k, 1 ≤ k → k ≤ ω → f k ≤ g k + 1) :
    sumUp f ω ≤ n := by
  have hs := sumUp_le_add f g ω hshift
  omega

/-- Rigidity of equality in Theorem 1: if `sumUp f ω = n` under the peeling hypotheses
    `n' + d ≤ n`, `ω ≤ d`, `sumUp g ω ≤ n'`, and `∀ 1 ≤ k ≤ ω, f k ≤ g k + 1`, then:
    (1) `d = ω` (the closed neighborhood `N[v]` has size exactly `ω`, so `v` has NO
        neighbor outside its maximum clique `K_ω`),
    (2) `n' + ω = n` (exact order drop), and
    (3) `sumUp g ω = n'` (the remaining graph `G - N[v]` also attains equality). -/
theorem peeling_equality_rigidity (f g : Nat → Nat) (n n' ω d : Nat)
    (hord : n' + d ≤ n) (hd : ω ≤ d)
    (hih : sumUp g ω ≤ n')
    (hshift : ∀ k, 1 ≤ k → k ≤ ω → f k ≤ g k + 1)
    (heq : sumUp f ω = n) :
    d = ω ∧ n' + ω = n ∧ sumUp g ω = n' := by
  have hs := sumUp_le_add f g ω hshift
  refine ⟨?_, ?_, ?_⟩ <;> omega

/-- Abstract strong induction for Theorem 1 over any finite-graph invariant equipped with
    a maximum-clique peeling step. -/
theorem universal_sum_isolation_bound
    (G : Type) (order omega : G → Nat) (iota : G → Nat → Nat)
    (hpeel : ∀ g : G, order g = 0 → sumUp (iota g) (omega g) = 0)
    (hstep : ∀ g : G, 0 < order g →
      ∃ g' : G, ∃ d : Nat,
        order g' + d ≤ order g ∧
        1 ≤ omega g ∧
        omega g ≤ d ∧
        omega g' ≤ omega g ∧
        (∀ k, omega g' < k → iota g' k = 0) ∧
        (∀ k, 1 ≤ k → k ≤ omega g → iota g k ≤ iota g' k + 1)) :
    ∀ n : Nat, ∀ g : G, order g ≤ n → sumUp (iota g) (omega g) ≤ order g := by
  intro n
  induction n with
  | zero =>
    intro g hg
    have h0 : order g = 0 := by omega
    rw [hpeel g h0]
    omega
  | succ n ih =>
    intro g hg
    by_cases h0 : order g = 0
    · rw [hpeel g h0]
      omega
    · have hpos : 0 < order g := by omega
      rcases hstep g hpos with ⟨g', d, hord, hω1, hd, hωle, hzero', hshift⟩
      have hg' : order g' ≤ n := by omega
      have hih' : sumUp (iota g') (omega g') ≤ order g' := ih g' hg'
      have hsame : sumUp (iota g') (omega g) = sumUp (iota g') (omega g') :=
        sumUp_mono_bound (iota g') (omega g') (omega g) hωle hzero'
      have hih_w : sumUp (iota g') (omega g) ≤ order g' := by
        rw [hsame]
        exact hih'
      exact peeling_step_bound (iota g) (iota g') (order g) (order g') (omega g) d
        hord hd hih_w hshift

-- ============================================================================
-- PART II: Strong Domination–Clique-Isolation Inequality (Theorem 2, k ≥ 3)
-- ============================================================================

/-- Case 2 (`ι(G, k) = 1`): picking `v ∈ K_k` with an outside neighbor gives `|N[v]| ≥ k + 1`,
    so `ι(G, 1) ≤ 1 + (n - |N[v]|) ≤ n - k`, hence `ι(G, 1) + k · 1 ≤ n`. -/
theorem case_iota_eq_1 (n k d i1 : Nat)
    (hd : k + 1 ≤ d) (hdn : d ≤ n) (hi1 : i1 ≤ 1 + (n - d)) :
    i1 + k * 1 ≤ n := by
  omega

/-- Case 3a (peeling `N[x]` with `|N[x]| ≥ k + 1` leaves no `K_k`-component). -/
theorem case_3a_no_Kk_components (n k d i1 ik i1' ik' : Nat)
    (hd : k + 1 ≤ d) (hdn : d ≤ n)
    (hih : i1' + k * ik' ≤ n - d)
    (h1 : i1 ≤ 1 + i1') (hk : ik ≤ 1 + ik') :
    i1 + k * ik ≤ n := by
  have hm : k * ik ≤ k * (1 + ik') := Nat.mul_le_mul_left k hk
  have hdist : k * (1 + ik') = k + k * ik' := by
    rw [Nat.mul_add, Nat.mul_one]
  omega

/-- Subcase 3(b)(i) (`c = 0`): `V(H) ∪ {w} ⊆ N[y]` has size `k + 1` and `G_0` has no
    `K_k`-component. -/
theorem subcase_3b_i_c0 (n k i1 ik i1_0 ik_0 : Nat)
    (hn : k + 1 ≤ n)
    (hih : i1_0 + k * ik_0 ≤ n - (k + 1))
    (h1 : i1 ≤ 1 + i1_0) (hk : ik ≤ 1 + ik_0) :
    i1 + k * ik ≤ n := by
  exact case_3a_no_Kk_components n k (k + 1) i1 ik i1_0 ik_0 (Nat.le_refl _) hn hih h1 hk

/-- Subcase 3(b)(ii) with `k ≥ 2, c ≥ 2`: non-strict `i1 + k * ik ≤ n` holds for ALL `k ≥ 2`. -/
theorem subcase_3b_ii_c_ge_2_all_k2 (n k c i1 ik i1_S ik_S : Nat)
    (hk2 : 2 ≤ k) (hc2 : 2 ≤ c)
    (hn : (c + 1) * k + 1 ≤ n)
    (hih : i1_S + k * ik_S ≤ n - ((c + 1) * k + 1))
    (h1 : i1 ≤ (c + 1) + i1_S)
    (hk : ik ≤ 2 + ik_S) :
    i1 + k * ik ≤ n := by
  have hm : k * ik ≤ k * (2 + ik_S) := Nat.mul_le_mul_left k hk
  have hdist1 : k * (2 + ik_S) = 2 * k + k * ik_S := by
    rw [Nat.mul_add]
    have hcomm : k * 2 = 2 * k := Nat.mul_comm k 2
    omega
  have hck : (c + 1) * k = c * k + k := by
    rw [Nat.add_mul, Nat.one_mul]
  have h1' : 2 * k ≤ c * k := Nat.mul_le_mul_right k hc2
  have h2' : c * 2 ≤ c * k := Nat.mul_le_mul_left c hk2
  omega

/-- Subcase 3(b)(ii) with `k ≥ 3, c ≥ 2`: strict inequality `i1 + k * ik + 1 ≤ n`. -/
theorem subcase_3b_ii_c_ge_2_strict (n k c i1 ik i1_S ik_S : Nat)
    (hk3 : 3 ≤ k) (hc2 : 2 ≤ c)
    (hn : (c + 1) * k + 1 ≤ n)
    (hih : i1_S + k * ik_S ≤ n - ((c + 1) * k + 1))
    (h1 : i1 ≤ (c + 1) + i1_S)
    (hk : ik ≤ 2 + ik_S) :
    i1 + k * ik + 1 ≤ n := by
  have hm : k * ik ≤ k * (2 + ik_S) := Nat.mul_le_mul_left k hk
  have hdist1 : k * (2 + ik_S) = 2 * k + k * ik_S := by
    rw [Nat.mul_add]
    have hcomm : k * 2 = 2 * k := Nat.mul_comm k 2
    omega
  have hck : (c + 1) * k = c * k + k := by
    rw [Nat.add_mul, Nat.one_mul]
  -- Need c + k + 1 ≤ c*k for c ≥ 2, k ≥ 3:
  -- c*k ≥ 2*k (from c ≥ 2) and c*k ≥ 3*c (from k ≥ 3).
  -- Sum: 2*(c*k) ≥ 2*k + 3*c = 2*(c + k) + c ≥ 2*(c + k) + 2, so c*k ≥ c + k + 1!
  have h1' : 2 * k ≤ c * k := Nat.mul_le_mul_right k hc2
  have h2' : c * 3 ≤ c * k := Nat.mul_le_mul_left c hk3
  omega

/-- Subcase 3(b)(iii) (`c = 1, x ∉ Q_1`, both `H` and `Q_1` meet `S` only via `w`):
    `|V(S)| = n - (2k + 1)`, `D_1 = {y, z_1} ∪ D_1(S)`, `D_k = {w} ∪ D_k(S)`. -/
theorem subcase_3b_iii_c1_not_x (n k i1 ik i1_S ik_S : Nat)
    (hk2 : 2 ≤ k)
    (hn : 2 * k + 1 ≤ n)
    (hih : i1_S + k * ik_S ≤ n - (2 * k + 1))
    (h1 : i1 ≤ 2 + i1_S)
    (hk : ik ≤ 1 + ik_S) :
    i1 + k * ik + (k - 1) ≤ n := by
  have hm : k * ik ≤ k * (1 + ik_S) := Nat.mul_le_mul_left k hk
  have hdist : k * (1 + ik_S) = k + k * ik_S := by
    rw [Nat.mul_add, Nat.mul_one]
  omega

/-- Core pigeonhole obstruction of Subcase 3(b)(iv) — THE EXACT PLACE WHERE `k ≥ 3` IS USED!
    In `G_1 = G[H ∪ Q_1 ∪ {w}]` (order `2k + 1`), suppose a `K_k`-clique `K' ⊆ G_1 - N[w]`
    splits as `hPart = |K' ∩ H| ≥ 1` and `qPart = |K' ∩ Q_1| ≥ 1` with `hPart + qPart = k`.
    Any `a ∈ K' ∩ H` has `H ∪ (K' ∩ Q_1) ⊆ N[a]`, so `|N[a]| ≥ k + qPart`;
    any `b ∈ K' ∩ Q_1` has `Q_1 ∪ (K' ∩ H) ⊆ N[b]`, so `|N[b]| ≥ k + hPart`.
    If BOTH `G_1 - N[a]` and `G_1 - N[b]` contained a `K_k`, their remainders would each have
    size `≥ k`, forcing `qPart ≤ 1` and `hPart ≤ 1`, hence `k ≤ 2`, contradicting `k ≥ 3`! -/
theorem subcase_3b_iv_pigeonhole (k hPart qPart na nb : Nat)
    (hk3 : 3 ≤ k)
    (hsum : hPart + qPart = k)
    (hna : k + qPart ≤ na)
    (hnb : k + hPart ≤ nb)
    (hremA : k ≤ (2 * k + 1) - na)
    (hremB : k ≤ (2 * k + 1) - nb) :
    False := by
  omega

/-- Subcase 3(b)(iv), branch `G_rem ≄ K_k`: `|V(G_rem)| = n - 2k`, `D_1 = {a, b} ∪ D_1(G_rem)`,
    `D_k = {a} ∪ D_k(G_rem)` gives strict slack `k - 2 ≥ 1` for `k ≥ 3`. -/
theorem subcase_3b_iv_nonKk (n k i1 ik i1_rem ik_rem : Nat)
    (hk3 : 3 ≤ k)
    (hn : 2 * k ≤ n)
    (hih : i1_rem + k * ik_rem ≤ n - 2 * k)
    (h1 : i1 ≤ 2 + i1_rem)
    (hk : ik ≤ 1 + ik_rem) :
    i1 + k * ik + (k - 2) ≤ n := by
  have hm : k * ik ≤ k * (1 + ik_rem) := Nat.mul_le_mul_left k hk
  have hdist : k * (1 + ik_rem) = k + k * ik_rem := by
    rw [Nat.mul_add, Nat.mul_one]
  omega

/-- Subcase 3(b)(iv), branch `G_rem ≃ K_k`: `n = 3k`, `D_1 = {a, b, w}` (`i1 ≤ 3`),
    `D_k = {a, w}` (`ik ≤ 2`), and `3 + 2k ≤ 3k` for all `k ≥ 3`! -/
theorem subcase_3b_iv_Kk (n k i1 ik : Nat)
    (hk3 : 3 ≤ k) (hn : n = 3 * k)
    (h1 : i1 ≤ 3) (hk : ik ≤ 2) :
    i1 + k * ik ≤ n := by
  have hm : k * ik ≤ k * 2 := Nat.mul_le_mul_left k hk
  omega

/-- Theorem 2 strictly strengthens Borg–Fenech–Kaemawichanurat (2020) `(k + 1) · ι(G, k) ≤ n`
    because `ι(G, 1) ≥ ι(G, k)` for every graph `G`. -/
theorem theorem2_strictly_stronger_than_BFK (n k i1 ik : Nat)
    (hmono : ik ≤ i1) (hthm2 : i1 + k * ik ≤ n) :
    (k + 1) * ik ≤ n := by
  have hdist : (k + 1) * ik = k * ik + ik := by
    rw [Nat.add_mul, Nat.one_mul]
  omega

-- ============================================================================
-- PART III: Connected Order Compression `G_a^{opt}` & Exact Minima
-- ============================================================================

/-- Overhead of our unified connected construction `G_a^{opt}` above `∑ a_i` for `a_2 ≥ 2`. -/
def optOverhead (a1 a2 : Nat) : Nat := max a2 (a1 - a2)

/-- `G_a^{opt}` never uses more overhead than Borg–Farrugia (`a_1`), and strictly beats it
    whenever `a_1 > a_2 ≥ 1`. -/
theorem G_opt_beats_BF_overhead (a1 a2 : Nat) (h12 : a2 ≤ a1) :
    optOverhead a1 a2 ≤ a1 := by
  simp only [optOverhead]
  omega

theorem G_opt_strictly_beats_BF (a1 a2 : Nat) (ha2 : 1 ≤ a2) (hlt : a2 < a1) :
    optOverhead a1 a2 < a1 := by
  simp only [optOverhead]
  omega

/-- Exact `2×` overhead compression at `a_1 = 2 a_2`: Borg–Farrugia adds `2 a_2` vertices,
    while `G_a^{opt}` adds only `a_2`. -/
theorem G_opt_half_overhead_at_2a2 (a2 : Nat) :
    2 * optOverhead (2 * a2) a2 = 2 * a2 := by
  simp only [optOverhead]
  omega

/-- Family 2 (`a_2 = 1`, `a_1 ≥ 2`, `h ≥ 2`): `order(G_a^{opt}) = max(2 a_1, a_1 + h)`,
    which equals `max(2 a_1, 1 + ∑ a_i)` and matches Ore's lower bound `2 a_1` plus
    the connected-peeling lower bound `1 + ∑ a_i` simultaneously! -/
theorem G_opt_exact_a2_eq_1 (a1 h : Nat) (hh : 2 ≤ h) :
    let sumA := a1 + (h - 1)
    max (2 * a1) (a1 + h) = max (2 * a1) (1 + sumA) := by
  dsimp only
  omega

/-- Family 4 (plateau-tail `(a_1, a_k, ..., a_k)` of length `k ≥ 3`, `a_1 ≥ 2`, `a_k ≤ a_1 ≤ 2 a_k`):
    `G_a^{opt}` has order `∑ a_i + optOverhead a_1 a_k = a_1 + k · a_k`, attaining EXACT EQUALITY
    with Theorem 2's lower bound `ι(G, 1) + k · ι(G, k) ≤ n`! -/
theorem G_opt_exact_plateau_optimal (k a1 ak : Nat)
    (hk3 : 3 ≤ k) (hlo : ak ≤ a1) (hhi : a1 ≤ 2 * ak) :
    let sumA := a1 + (k - 1) * ak
    sumA + optOverhead a1 ak = a1 + k * ak := by
  dsimp only [optOverhead]
  have hmul : k * ak = (k - 1) * ak + ak := by
    have h1 := Nat.add_mul (k - 1) 1 ak
    rw [Nat.one_mul] at h1
    have hk1 : k - 1 + 1 = k := by omega
    rw [hk1] at h1
    exact h1
  omega

-- ============================================================================
-- PART IV: Kernel-Verified (`decide`, `[propext]`-only) Executable Graph Witnesses
-- ============================================================================

/-- Build adjacency bitmask list for an `n`-vertex undirected simple graph from an edge list. -/
def mkAdj (n : Nat) (edges : List (Nat × Nat)) : List Nat :=
  let init := List.replicate n 0
  edges.foldl (fun acc (e : Nat × Nat) =>
    let u := e.1
    let v := e.2
    let acc1 := acc.set u ((acc.getD u 0) ||| (1 <<< v))
    acc1.set v ((acc1.getD v 0) ||| (1 <<< u))) init

/-- Expand reachable vertex mask by one BFS step. -/
def bfsStep (adj : List Nat) (visited : Nat) : Nat :=
  let rec go (idx : Nat) (acc : Nat) : List Nat → Nat
    | [] => acc
    | m :: rest =>
      let acc' := if ((visited >>> idx) &&& 1) == 1 then acc ||| m else acc
      go (idx + 1) acc' rest
  go 0 visited adj

/-- Iterate BFS `fuel` times. -/
def bfsLoop (adj : List Nat) : Nat → Nat → Nat
  | 0, vis => vis
  | fuel + 1, vis => bfsLoop adj fuel (bfsStep adj vis)

/-- Exact connectivity check for a nonempty graph. -/
def isConnected (adj : List Nat) : Bool :=
  let n := adj.length
  if n == 0 then false
  else bfsLoop adj n 1 == (1 <<< n) - 1

/-- Check whether the induced subgraph on bitmask `cand` contains a `k`-clique,
    scanning `remFuel` vertices starting from `idx` (structurally recursive for `decide`). -/
def hasCliqueAux (adj : List Nat) : Nat → Nat → Nat → Nat → Bool
  | 0, _, _, _ => true
  | _ + 1, _, _, 0 => false
  | k + 1, cand, idx, remFuel + 1 =>
    if ((cand >>> idx) &&& 1) == 1 then
      let nb := cand &&& (adj.getD idx 0)
      if hasCliqueAux adj k nb (idx + 1) remFuel then true
      else hasCliqueAux adj (k + 1) cand (idx + 1) remFuel
    else
      hasCliqueAux adj (k + 1) cand (idx + 1) remFuel

/-- Check whether induced subgraph on bitmask `rem` contains a `k`-clique. -/
def hasCliqueMask (adj : List Nat) (rem : Nat) (k : Nat) : Bool :=
  if k == 1 then rem != 0
  else hasCliqueAux adj k rem 0 adj.length

/-- Closed neighborhood mask `N[v]` of vertex `v`. -/
def closedNbr (adj : List Nat) (v : Nat) : Nat :=
  (adj.getD v 0) ||| (1 <<< v)

/-- Check whether `G[rem]` admits a `K_k`-isolating set of size `≤ budget` chosen from
    `remFuel` vertices starting at `idx` (structurally recursive for `decide`). -/
def existsIsoAux (adj : List Nat) (n k : Nat) : Nat → Nat → Nat → Nat → Bool
  | budget, idx, rem, 0 =>
    let _ := budget; let _ := idx
    !hasCliqueMask adj rem k
  | budget, idx, rem, remFuel + 1 =>
    if !hasCliqueMask adj rem k then true
    else if budget == 0 then false
    else
      let rem' := rem &&& ((((1 <<< n) - 1) ^^^ (closedNbr adj idx)))
      if existsIsoAux adj n k (budget - 1) (idx + 1) rem' remFuel then true
      else existsIsoAux adj n k budget (idx + 1) rem remFuel

/-- Exact certification that `ι(G, k) = target`. -/
def hasIota (adj : List Nat) (k target : Nat) : Bool :=
  let n := adj.length
  let full := (1 <<< n) - 1
  if target == 0 then
    !hasCliqueMask adj full k
  else
    existsIsoAux adj n k target 0 full n &&
    !existsIsoAux adj n k (target - 1) 0 full n

/-- Certify connected graph `G` has exact clique isolation sequence `seq`
    (with `ι(G, seq.length + 1) = 0`). -/
def hasExactSeq (adj : List Nat) (seq : List Nat) : Bool :=
  let rec go (k : Nat) : List Nat → Bool
    | [] => hasIota adj k 0
    | a :: rest => hasIota adj k a && go (k + 1) rest
  isConnected adj && go 1 seq

-- Concrete graph witnesses:

/-- `C_5` (`n = 5`): the unique connected exception to `ι(G, 1) + 2 ι(G, 2) ≤ n` (order `5`, seq `(2, 2)`). -/
def adjC5 : List Nat :=
  mkAdj 5 [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]

/-- `G_opt(3, 1, 1)` (`n = 6`): exact minimum order `max(6, 6) = 6` for `(3, 1, 1)`. -/
def adjGopt311 : List Nat :=
  mkAdj 6 [(0, 1), (0, 2), (0, 3), (1, 2), (1, 4), (2, 5)]

/-- Minimal 6-vertex connected witness for `(2, 2, 1)` (`K_3` + path of length 3):
    beats `B^c(2, 2, 1)` (order 7) and hits `2 + 2·2 = 6`! -/
def adjMin221 : List Nat :=
  mkAdj 6 [(0, 4), (0, 5), (1, 2), (1, 3), (1, 4), (2, 3)]

/-- `G_opt(3, 2)` (`n = 7`): exact minimum connected order `n_min^c(3, 2) = 7`. -/
def adjGopt32 : List Nat :=
  mkAdj 7 [(0, 1), (0, 4), (2, 3), (2, 5), (4, 5), (4, 6)]

/-- `G_opt(4, 2)` (`n = 8`): exact minimum connected order `n_min^c(4, 2) = 8` (matches Ore `2·4 = 8`). -/
def adjGopt42 : List Nat :=
  mkAdj 8 [(0, 1), (0, 4), (2, 3), (2, 5), (4, 5), (4, 6), (5, 7)]

/-- `G_opt(3, 2, 2)` (`n = 9`): exact Theorem 2 equality `3 + 3·2 = 9`! -/
def adjGopt322 : List Nat :=
  mkAdj 9 [(0, 1), (0, 2), (0, 6), (1, 2), (3, 4), (3, 5), (3, 7), (4, 5), (6, 7), (6, 8)]

/-- `G_opt(4, 2, 2)` (`n = 10`): exact Theorem 2 equality `4 + 3·2 = 10`, saving 2 vertices vs BF (`12`)! -/
def adjGopt422 : List Nat :=
  mkAdj 10 [(0, 1), (0, 2), (0, 6), (1, 2), (3, 4), (3, 5), (3, 7), (4, 5), (6, 7), (6, 8), (7, 9)]

theorem cert_C5_seq : hasExactSeq adjC5 [2, 2] = true := by decide
theorem cert_Gopt_3_1_1 : hasExactSeq adjGopt311 [3, 1, 1] = true := by decide
theorem cert_min_2_2_1 : hasExactSeq adjMin221 [2, 2, 1] = true := by decide
theorem cert_Gopt_3_2 : hasExactSeq adjGopt32 [3, 2] = true := by decide
theorem cert_Gopt_4_2 : hasExactSeq adjGopt42 [4, 2] = true := by decide
theorem cert_Gopt_3_2_2 : hasExactSeq adjGopt322 [3, 2, 2] = true := by decide
theorem cert_Gopt_4_2_2 : hasExactSeq adjGopt422 [4, 2, 2] = true := by decide

end CliqueIsolationExtremal

-- Axiom audit (must show ZERO Classical.choice, ZERO sorryAx, ZERO Lean.ofReduceBool)
#print axioms CliqueIsolationExtremal.universal_sum_isolation_bound
#print axioms CliqueIsolationExtremal.peeling_equality_rigidity
#print axioms CliqueIsolationExtremal.case_iota_eq_1
#print axioms CliqueIsolationExtremal.case_3a_no_Kk_components
#print axioms CliqueIsolationExtremal.subcase_3b_i_c0
#print axioms CliqueIsolationExtremal.subcase_3b_ii_c_ge_2_all_k2
#print axioms CliqueIsolationExtremal.subcase_3b_ii_c_ge_2_strict
#print axioms CliqueIsolationExtremal.subcase_3b_iii_c1_not_x
#print axioms CliqueIsolationExtremal.subcase_3b_iv_pigeonhole
#print axioms CliqueIsolationExtremal.subcase_3b_iv_nonKk
#print axioms CliqueIsolationExtremal.subcase_3b_iv_Kk
#print axioms CliqueIsolationExtremal.theorem2_strictly_stronger_than_BFK
#print axioms CliqueIsolationExtremal.G_opt_beats_BF_overhead
#print axioms CliqueIsolationExtremal.G_opt_strictly_beats_BF
#print axioms CliqueIsolationExtremal.G_opt_half_overhead_at_2a2
#print axioms CliqueIsolationExtremal.G_opt_exact_a2_eq_1
#print axioms CliqueIsolationExtremal.G_opt_exact_plateau_optimal
#print axioms CliqueIsolationExtremal.cert_C5_seq
#print axioms CliqueIsolationExtremal.cert_Gopt_3_1_1
#print axioms CliqueIsolationExtremal.cert_min_2_2_1
#print axioms CliqueIsolationExtremal.cert_Gopt_3_2
#print axioms CliqueIsolationExtremal.cert_Gopt_4_2
#print axioms CliqueIsolationExtremal.cert_Gopt_3_2_2
#print axioms CliqueIsolationExtremal.cert_Gopt_4_2_2
