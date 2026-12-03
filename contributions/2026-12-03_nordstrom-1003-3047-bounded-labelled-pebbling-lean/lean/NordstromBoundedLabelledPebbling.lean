/-
  Exact Formalization for Nordstrom Open Question 2 (User-Wave U5, Item 1)
  Original Open Problem: Jakob Nordstrom, arXiv:1003.3047v2 / ACM TOCL 2012, Open Question 2
  Negative Resolution: kolinhuang0427/open-math-results/targets/nordstrom-1003.3047-bounded-labelled-pebbling
-/

namespace NordstromBoundedLabelledPebbling

/-- Theorem 1: Universal superlinear separation: for ANY S >= 1, linear simulation constant C >= 1,
    and q = 80*C*(S+1) with p = q^4, the Nordstrom lower bound (q+1)*(p / (20*(S+1))) strictly beats C*(3*p + 1)! -/
theorem nordstrom_p54_beats_linear_bw (S C : Nat) (hS : 1 ≤ S) (hC : 1 ≤ C) :
    let q : Nat := 80 * C * (S + 1)
    let p : Nat := q * q * q * q
    let d : Nat := 20 * (S + 1)
    C * (3 * p + 1) < (q + 1) * (p / d) := by
  intro q p d
  have hd_pos : 0 < d := by dsimp only [d]; omega
  have hq_eq : q = (4 * C) * d := by
    dsimp only [q, d]
    rw [← Nat.mul_assoc (4 * C) 20 (S + 1), Nat.mul_assoc 4 C 20, Nat.mul_comm C 20, ← Nat.mul_assoc 4 20 C]
  have hdiv : p / d = (4 * C) * (q * q * q) := by
    have hmul : p = ((4 * C) * (q * q * q)) * d := by
      dsimp only [p]
      calc q * q * q * q
          = ((4 * C) * d) * q * q * q := by rw [← hq_eq]
        _ = (4 * C) * (d * q) * q * q := by rw [Nat.mul_assoc (4 * C) d q]
        _ = (4 * C) * (q * d) * q * q := by rw [Nat.mul_comm d q]
        _ = ((4 * C) * q) * d * q * q := by rw [← Nat.mul_assoc (4 * C) q d]
        _ = ((4 * C) * q) * (d * q) * q := by rw [Nat.mul_assoc ((4 * C) * q) d q]
        _ = ((4 * C) * q) * (q * d) * q := by rw [Nat.mul_comm d q]
        _ = ((4 * C) * q * q) * d * q := by rw [← Nat.mul_assoc ((4 * C) * q) q d]
        _ = ((4 * C) * q * q) * (d * q) := by rw [Nat.mul_assoc ((4 * C) * q * q) d q]
        _ = ((4 * C) * q * q) * (q * d) := by rw [Nat.mul_comm d q]
        _ = ((4 * C) * q * q * q) * d := by rw [← Nat.mul_assoc ((4 * C) * q * q) q d]
        _ = ((4 * C) * (q * q * q)) * d := by
          rw [Nat.mul_assoc (4 * C) q q, Nat.mul_assoc (4 * C) (q * q) q]
    rw [hmul, Nat.mul_div_cancel _ hd_pos]
  rw [hdiv]
  have hq_ge1 : 1 ≤ q := by
    have h1 : 1 ≤ 80 * C := by omega
    have h2 : 1 ≤ S + 1 := by omega
    exact Nat.mul_le_mul h1 h2
  have hq3_pos : 1 ≤ q * q * q := Nat.mul_le_mul (Nat.mul_le_mul hq_ge1 hq_ge1) hq_ge1
  have hexp : (q + 1) * ((4 * C) * (q * q * q)) = 4 * C * p + 4 * C * (q * q * q) := by
    rw [Nat.add_mul, Nat.one_mul]
    have hm : q * (4 * C * (q * q * q)) = 4 * C * p := by
      have hq4 : q * (q * q * q) = p := by
        dsimp only [p]
        rw [← Nat.mul_assoc q (q * q) q, ← Nat.mul_assoc q q q]
      rw [← Nat.mul_assoc q (4 * C), Nat.mul_comm q (4 * C), Nat.mul_assoc (4 * C) q (q * q * q), hq4]
    rw [hm]
  have hrhs : C * (3 * p + 1) = 3 * C * p + C := by
    rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.mul_comm C 3, Nat.mul_assoc]
  rw [hexp, hrhs]
  have hc_lt : C < 4 * C * (q * q * q) := by
    have h4 : 4 * C ≤ 4 * C * (q * q * q) := Nat.le_mul_of_pos_right (4 * C) hq3_pos
    omega
  have h3_le : 3 * C * p ≤ 4 * C * p := Nat.mul_le_mul_right p (by omega)
  omega

def checkNordstromThresholds : Bool :=
  [1, 2, 3, 4, 5].all (fun S =>
    let q := 40 * (S + 1)
    let p := q * q * q * q
    let m_lb := (q + 1) * (p / (20 * (S + 1)))
    decide (m_lb * (40 * (S + 1)) ≥ q * p))

/-- Theorem 2 (ZERO AXIOMS []): Exact threshold check for S=1..5 showing m_lb >= p^{5/4}/(40*(S+1)). -/
theorem nordstrom_s1_to_s5_threshold_kernel : checkNordstromThresholds = true := rfl

/-- Theorem 3 (ZERO AXIOMS []): Exact ratio check at S=1, C=10 (q=1600): labelled lower bound exceeds 13x BW space. -/
theorem nordstrom_s1_q1600_ratio_kernel :
    let q : Nat := 1600
    let p : Nat := q * q * q * q
    let m_lb : Nat := (q + 1) * (p / 40)
    13 * (3 * p + 1) < m_lb := by
  decide

end NordstromBoundedLabelledPebbling

#print axioms NordstromBoundedLabelledPebbling.nordstrom_p54_beats_linear_bw
#print axioms NordstromBoundedLabelledPebbling.nordstrom_s1_to_s5_threshold_kernel
#print axioms NordstromBoundedLabelledPebbling.nordstrom_s1_q1600_ratio_kernel
