/-
Wave DK-5 (arXiv:2612.03022 — Wen-Jing Wei, Feng-Li Yan, Ting Gao):
The success probability of quantum teleportation based on the elegant joint
measurement (EJM).

Zero-dependency Lean 4.36.0 constructive proofs (0 sorry, 0 warnings,
0 Classical.choice):
1. `ejm_teleportation_exact_collapse_and_symmetry`: For ANY normalized bipartite
   channel (a2 + b2 = S, 0 <= b2 <= a2) and ANY normalized partially entangled
   measurement basis (c2 + d2 = S, 0 <= d2 <= c2, scale S > 0), the cleared
   probabilistic teleportation success probability satisfies:
     2*b2*d2 + 2*min(a2*d2, b2*c2) = 2*S*min(b2, d2),
   proving BOTH exact algebraic collapse AND exact channel-measurement symmetry
   P_succ(a2, b2; c2, d2) = P_succ(c2, d2; a2, b2)!
2. `ejm_unitarity_ceiling_and_rigidity`: Under the same normalization:
   (a) 2*min(b2, d2) <= S (probability <= 1);
   (b) 2*min(b2, d2) = S  <->  (a2 = b2 /\ c2 = d2)
       (unit success probability IF AND ONLY IF BOTH channel AND EJM basis
       are maximally entangled!);
   (c) at the BSM limit c2 = d2, 2*min(b2, d2) = 2*b2!
3. `ejm_theta_basis_exact_orthonormality`: For ANY (c, s : Int) with c^2 + s^2 = R2,
   the 4-state generalized Bell/EJM basis {(c,0,0,s), (s,0,0,-c), (0,c,s,0), (0,s,-c,0)}
   has exact Gram matrix R2 * I_4 (all 4 squared norms = R2, all 6 pairwise inner
   products = 0)!
-/

namespace WaveDK5EJMTeleportationSuccess

def iMin (x y : Int) : Int := if x ≤ y then x else y

/-- Theorem 1: Exact algebraic collapse AND exact channel-measurement symmetry of
    probabilistic teleportation success probability:
      2*b2*d2 + 2*min(a2*d2, b2*c2) = 2*S*min(b2, d2)! -/
theorem ejm_teleportation_exact_collapse_and_symmetry (S a2 b2 c2 d2 : Int)
    (hS : 0 < S) (hab : a2 + b2 = S) (hcd : c2 + d2 = S) :
    2 * b2 * d2 + 2 * iMin (a2 * d2) (b2 * c2) = 2 * S * iMin b2 d2 ∧
    2 * b2 * d2 + 2 * iMin (a2 * d2) (b2 * c2) =
      2 * d2 * b2 + 2 * iMin (c2 * b2) (d2 * a2) := by
  have hcol : ∀ (x1 x2 y1 y2 : Int), x1 + x2 = S → y1 + y2 = S →
      2 * x2 * y2 + 2 * iMin (x1 * y2) (x2 * y1) = 2 * S * iMin x2 y2 := by
    intro x1 x2 y1 y2 hx hy
    unfold iMin
    have hdiff : x1 * y2 - x2 * y1 = S * (y2 - x2) := by
      have hx1 : x1 = S - x2 := by omega
      have hy1 : y1 = S - y2 := by omega
      rw [hx1, hy1, Int.sub_mul, Int.mul_sub, Int.mul_sub, Int.mul_comm x2 y2, Int.mul_comm S y2, Int.mul_comm S x2]
      omega
    have hsum_y : 2 * x2 * y2 + 2 * (x2 * y1) = 2 * S * x2 := by
      have : x2 * y2 + x2 * y1 = x2 * S := by rw [← Int.mul_add, Int.add_comm y2 y1, hy]
      rw [Int.mul_assoc 2 x2 y2, ← Int.mul_add, this, Int.mul_comm x2 S, ← Int.mul_assoc 2 S x2]
    have hsum_x : 2 * x2 * y2 + 2 * (x1 * y2) = 2 * S * y2 := by
      have : x2 * y2 + x1 * y2 = S * y2 := by rw [← Int.add_mul, Int.add_comm x2 x1, hx]
      rw [Int.mul_assoc 2 x2 y2, ← Int.mul_add, this, ← Int.mul_assoc 2 S y2]
    split <;> split
    · -- x1*y2 <= x2*y1 and x2 <= y2 => S*(y2 - x2) = 0 => x1*y2 = x2*y1
      have hge : 0 ≤ S * (y2 - x2) := Int.mul_nonneg (by omega) (by omega)
      omega
    · exact hsum_x
    · exact hsum_y
    · -- x2*y1 < x1*y2 and y2 < x2 => S*(x2 - y2) > 0 => contradiction!
      have hpos : 0 < S * (x2 - y2) := Int.mul_pos hS (by omega)
      have hneg : S * (y2 - x2) = -(S * (x2 - y2)) := by
        have : y2 - x2 = -(x2 - y2) := by omega
        rw [this, Int.mul_neg]
      omega
  have hc1 := hcol a2 b2 c2 d2 hab hcd
  have hc2 := hcol c2 d2 a2 b2 hcd hab
  have hmin_sym : iMin b2 d2 = iMin d2 b2 := by
    unfold iMin
    split <;> split <;> omega
  refine ⟨hc1, ?_⟩
  rw [hc1, hc2, hmin_sym]

/-- Theorem 2: Unitarity ceiling P_succ <= 1, exact deterministic-teleportation
    rigidity P_succ = 1 <-> (a2 = b2 /\ c2 = d2), and BSM limit P_succ = 2*b2! -/
theorem ejm_unitarity_ceiling_and_rigidity (S a2 b2 c2 d2 : Int)
    (hab : a2 + b2 = S) (hcd : c2 + d2 = S)
    (hba : b2 ≤ a2) (hdc : d2 ≤ c2) :
    2 * iMin b2 d2 ≤ S ∧
    (2 * iMin b2 d2 = S ↔ (a2 = b2 ∧ c2 = d2)) ∧
    (c2 = d2 → 2 * iMin b2 d2 = 2 * b2) := by
  have hm_eq : (b2 ≤ d2 ∧ iMin b2 d2 = b2) ∨ (d2 < b2 ∧ iMin b2 d2 = d2) := by
    unfold iMin
    split
    · exact Or.inl ⟨‹_›, rfl⟩
    · exact Or.inr ⟨by omega, rfl⟩
  rcases hm_eq with ⟨hbd, hm⟩ | ⟨hdb, hm⟩
  · rw [hm]
    exact ⟨by omega, ⟨fun h => ⟨by omega, by omega⟩, fun ⟨h1, h2⟩ => by omega⟩, fun _ => rfl⟩
  · rw [hm]
    exact ⟨by omega, ⟨fun h => ⟨by omega, by omega⟩, fun ⟨h1, h2⟩ => by omega⟩, fun h => by omega⟩

def dot4 (u v : Int × Int × Int × Int) : Int :=
  u.1 * v.1 + u.2.1 * v.2.1 + u.2.2.1 * v.2.2.1 + u.2.2.2 * v.2.2.2

/-- Theorem 3: Exact Gram = R2 * I_4 orthonormality of the 4-state theta-parameterized
    generalized Bell/EJM two-qubit basis for ALL (c, s : Int) with c^2 + s^2 = R2! -/
theorem ejm_theta_basis_exact_orthonormality (c s R2 : Int) (hcs : c * c + s * s = R2) :
    let v1 : Int × Int × Int × Int := (c, 0, 0, s)
    let v2 : Int × Int × Int × Int := (s, 0, 0, -c)
    let v3 : Int × Int × Int × Int := (0, c, s, 0)
    let v4 : Int × Int × Int × Int := (0, s, -c, 0)
    dot4 v1 v1 = R2 ∧ dot4 v2 v2 = R2 ∧ dot4 v3 v3 = R2 ∧ dot4 v4 v4 = R2 ∧
    dot4 v1 v2 = 0 ∧ dot4 v1 v3 = 0 ∧ dot4 v1 v4 = 0 ∧
    dot4 v2 v3 = 0 ∧ dot4 v2 v4 = 0 ∧ dot4 v3 v4 = 0 := by
  unfold dot4
  dsimp only
  have hneg : (-c) * (-c) = c * c := Int.neg_mul_neg c c
  have hcm1 : s * (-c) = -(c * s) := by rw [Int.mul_neg, Int.mul_comm s c]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · omega
  · rw [hneg]; omega
  · omega
  · rw [hneg]; omega
  · rw [hcm1]; omega
  · omega
  · omega
  · omega
  · omega
  · rw [hcm1]; omega

#print axioms ejm_teleportation_exact_collapse_and_symmetry
#print axioms ejm_unitarity_ceiling_and_rigidity
#print axioms ejm_theta_basis_exact_orthonormality

end WaveDK5EJMTeleportationSuccess
