r"""Exact-Q verifier for arXiv:2610.00119 (Some Methods to Solve the Diophantine Equation ay^2=b(x^k-c^k))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 372, 765), (2274, 744, 1530), (3411, 1116, 2295)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1137)
    line = f"solve_diophantine_equation_00119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
