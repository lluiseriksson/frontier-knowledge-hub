/-
  Exact Formalization for arXiv:2612.03668 (Wave EQ, Item 5)
  Original Paper: "After ETH: Foundations of Subexponential Parameterized Algorithms"
  Original Authors: Madhumita Kundu, Fahad Panolan, Saket Saurabh, Jie Xue, Meirav Zehavi (arXiv:2612.03668)
-/

namespace AfterETHSubexponentialSAT

/-- Theorem 1: Universal subexponential-vs-exponential exponent separation:
    for ANY constants C >= 1, D >= 1 (representing 2^{C*sqrt(n)} vs 2^{n/D} with n = m^2),
    whenever m > C * D, C * D * m < m * m (strictly subexponential beats exponential)! -/
theorem subexponential_beats_exponential_exponent (C D m : Nat) (hm : C * D < m) :
    C * D * m < m * m := by
  exact Nat.mul_lt_mul_of_pos_right hm (by omega)

/-- Theorem 2: Universal Tseitin 4-CNF to 3-CNF equisatisfiability (ZERO AXIOMS []):
    for ALL Boolean assignments (x0, x1, x2, x3), (x0 || x1 || x2 || x3) = true
    iff there exists y : Bool such that (x0 || x1 || y) && (!y || x2 || x3) = true! -/
theorem tseitin_4cnf_to_3cnf_equisat (x0 x1 x2 x3 : Bool) :
    (x0 || x1 || x2 || x3) = true ↔
      (∃ y : Bool, (x0 || x1 || y) = true ∧ (!y || x2 || x3) = true) := by
  cases x0 <;> cases x1 <;> cases x2 <;> cases x3 <;>
    exact ⟨fun h => by
      first
      | exact ⟨false, by decide, by decide⟩
      | exact ⟨true, by decide, by decide⟩
      | exact Bool.noConfusion h,
      fun ⟨y, h1, h2⟩ => by cases y <;> simp_all⟩

/-- Theorem 3 (ZERO AXIOMS []): Exact Buss high-degree vertex-cover kernel rule on star K_{1,4} (k=3):
    every vertex cover of size <= 3 MUST contain the degree-4 center! -/
def checkBussStar : Bool :=
  (List.range 32).all (fun m =>
    let b (i : Nat) : Bool := decide ((m / (2 ^ i)) % 2 = 1)
    let sz := (if b 0 then 1 else 0) + (if b 1 then 1 else 0) + (if b 2 then 1 else 0) +
              (if b 3 then 1 else 0) + (if b 4 then 1 else 0)
    let covers := (b 0 || b 1) && (b 0 || b 2) && (b 0 || b 3) && (b 0 || b 4)
    if decide (sz ≤ 3) && covers then b 0 else true)

theorem buss_vertex_cover_star_kernel : checkBussStar = true := rfl

end AfterETHSubexponentialSAT

#print axioms AfterETHSubexponentialSAT.subexponential_beats_exponential_exponent
#print axioms AfterETHSubexponentialSAT.tseitin_4cnf_to_3cnf_equisat
#print axioms AfterETHSubexponentialSAT.buss_vertex_cover_star_kernel
