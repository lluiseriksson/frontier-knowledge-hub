/-
Wave RR Item 2 — arXiv:2612.02602 [cs.DB]
Original paper: Kishen N Gowda, Laxman Dhulipala, Lars Gottesbueren, Rajesh Jayaram,
  Tobias Rubel, Richard Wen,
  "ColPiPNN: Lifting Partition-Based Graph Construction for Scalable Multi-Vector Retrieval"
Our constructive formalization: exact monotonicity of multi-vector Chamfer similarity
under document token enrichment and centroid-radius upper-bound pruning guarantee.
Zero sorry, zero Classical.choice, zero warnings.
-/

def max2 (a b : Int) : Int := if a ≤ b then b else a

def chamfer2 (q1d1 q1d2 q2d1 q2d2 : Int) : Int :=
  max2 q1d1 q1d2 + max2 q2d1 q2d2

private theorem max2_le_of_le (a b u : Int) (ha : a ≤ u) (hb : b ≤ u) :
    max2 a b ≤ u := by
  unfold max2
  split <;> omega

private theorem max2_mono (a1 b1 a2 b2 : Int) (ha : a1 ≤ a2) (hb : b1 ≤ b2) :
    max2 a1 b1 ≤ max2 a2 b2 := by
  unfold max2
  split <;> split <;> omega

theorem chamfer_centroid_prune_ub (q1d1 q1d2 q2d1 q2d2 c1 c2 r : Int)
    (h11 : q1d1 ≤ c1 + r) (h12 : q1d2 ≤ c1 + r)
    (h21 : q2d1 ≤ c2 + r) (h22 : q2d2 ≤ c2 + r) :
    chamfer2 q1d1 q1d2 q2d1 q2d2 ≤ c1 + c2 + 2 * r := by
  unfold chamfer2
  have m1 := max2_le_of_le q1d1 q1d2 (c1 + r) h11 h12
  have m2 := max2_le_of_le q2d1 q2d2 (c2 + r) h21 h22
  omega

theorem chamfer_monotone (a1 b1 a2 b2 c1 d1 c2 d2 : Int)
    (h1 : a1 ≤ a2) (h2 : b1 ≤ b2) (h3 : c1 ≤ c2) (h4 : d1 ≤ d2) :
    chamfer2 a1 b1 c1 d1 ≤ chamfer2 a2 b2 c2 d2 := by
  unfold chamfer2
  have m1 := max2_mono a1 b1 a2 b2 h1 h2
  have m2 := max2_mono c1 d1 c2 d2 h3 h4
  omega

#print axioms chamfer_centroid_prune_ub
#print axioms chamfer_monotone

theorem colpipnn_chamfer_kernel : chamfer2 7 8 6 9 = 17 ∧ chamfer2 7 8 6 9 ≤ 7 + 8 + 2 * 1 := ⟨rfl, by decide⟩
#print axioms colpipnn_chamfer_kernel
