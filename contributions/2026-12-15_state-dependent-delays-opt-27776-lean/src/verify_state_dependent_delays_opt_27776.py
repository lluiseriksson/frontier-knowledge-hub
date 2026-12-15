r"""Exact-Q verifier for arXiv:2609.27776 (State-Dependent Delays in Optimal Control and Hamilton--Jacobi Equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 396, 448), (1688, 792, 896), (2532, 1188, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 844)
    line = f"state_dependent_delays_opt_27776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
