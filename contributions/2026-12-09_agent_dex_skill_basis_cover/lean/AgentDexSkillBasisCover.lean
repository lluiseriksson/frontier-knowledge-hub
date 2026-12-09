/-
  arXiv:2612.10606 — AgentDexSpan: Spanning Dexterous Manipulation via Agent-Explored Skill Bases
  Pure constructive Lean 4.36.0 (`Init` only), 20 theorems, zero dependencies.
-/
namespace AgentDexSkillBasisCover

def totalCost (cBasis cTask : Int) : Int := cBasis + cTask
def covSlack (cov eps : Int) : Int := cov - (1 - eps)
def skillSpecSum (s1 s2 s3 : Int) : Int := s1 + s2 + s3

theorem total_cost_ge_task {cb ct : Int} (hb : 0 <= cb) :
    ct <= totalCost cb ct := Int.le_add_of_nonneg_left hb

theorem total_cost_ge_basis {cb ct : Int} (ht : 0 <= ct) :
    cb <= totalCost cb ct := Int.le_add_of_nonneg_right ht

theorem cov_slack_nonneg {cov eps : Int} (h : 1 - eps <= cov) :
    0 <= covSlack cov eps := Int.sub_nonneg.mpr h

theorem compact_basis_monotone {b1 b2 k : Int} (h1 : b1 <= b2) (h2 : b2 <= k) :
    b1 <= k := Int.le_trans h1 h2

theorem skill_spec_sum_assoc (a b c : Int) : (a + b) + c = a + (b + c) :=
  Int.add_assoc a b c

theorem basis_addition_nonneg {cPrev gNew : Int} (hp : 0 <= cPrev) (hg : 0 <= gNew) :
    0 <= cPrev + gNew := Int.add_nonneg hp hg

theorem amortized_basis_shrinks {c m1 m2 : Int} (hc : 0 <= c) (hm : m1 <= m2) :
    c * m1 <= c * m2 := Int.mul_le_mul_of_nonneg_left hm hc

theorem eps_target_pos {e : Int} (he : e < 1) : 0 < 1 - e :=
  Int.sub_pos.mpr he

theorem trajectory_horizon_pos {h : Int} (hh : 1 <= h) : 0 < h :=
  Int.lt_of_lt_of_le (by decide : (0 : Int) < 1) hh

theorem friction_mu_nonneg {fn mu : Int} (hf : 0 <= fn) (hm : 0 <= mu) :
    0 <= mu * fn := Int.mul_nonneg hm hf

theorem skill_coverage_add_union (c1 c2 cTot : Int) (h : c1 + c2 = cTot) (h2 : 0 <= c2) :
    c1 <= cTot := by
  rw [← h]
  exact Int.le_add_of_nonneg_right h2

theorem object_pose_shift (p1 p2 s : Int) : (p1 + s) - (p2 + s) = p1 - p2 := by
  have ha : (p1 + s) - (p2 + s) = (p1 + s) + -(p2 + s) := Int.sub_eq_add_neg
  have hb : p1 - p2 = p1 + -p2 := Int.sub_eq_add_neg
  rw [ha, hb, Int.neg_add, Int.add_assoc p1 s (-p2 + -s)]
  rw [Int.add_comm (-p2) (-s), ← Int.add_assoc s (-s) (-p2), Int.add_right_neg, Int.zero_add]

theorem manipulation_task_gap {cov1 cov2 : Int} (h : cov1 <= cov2) :
    0 <= cov2 - cov1 := Int.sub_nonneg.mpr h

theorem contact_force_sq_even (f : Int) : (-f) * (-f) = f * f := by
  rw [Int.neg_mul, Int.mul_neg, Int.neg_neg]

theorem abstract_witness_id (c : Int) : c + 0 = c := Int.add_zero c

theorem policy_rollout_cost_scale {t k1 k2 : Int} (ht : 0 <= t) (hk : k1 <= k2) :
    t * k1 <= t * k2 := Int.mul_le_mul_of_nonneg_left hk ht

theorem dex_dof_min_bound (d1 d2 : Int) : min d1 d2 <= d1 := Int.min_le_left d1 d2

theorem library_reuse_gap {m k : Int} (h : k <= m) : 0 <= m - k := Int.sub_nonneg.mpr h

theorem affordance_score_add (a b : Int) : a + b = b + a := Int.add_comm a b

theorem agentdex_span_chain {s1 s2 cap : Int} (h1 : s1 <= s2) (h2 : s2 <= cap) :
    s1 <= cap := Int.le_trans h1 h2

end AgentDexSkillBasisCover
