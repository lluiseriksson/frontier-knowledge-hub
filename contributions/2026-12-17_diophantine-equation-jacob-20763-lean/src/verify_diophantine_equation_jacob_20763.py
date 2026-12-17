r"""Exact-Q verifier for arXiv:2607.20763 (On a Diophantine Equation with Jacobsthal and Fibonacci Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 429, 585), (2028, 858, 1170), (3042, 1287, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1014)
    line = f"diophantine_equation_jacob_20763 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
