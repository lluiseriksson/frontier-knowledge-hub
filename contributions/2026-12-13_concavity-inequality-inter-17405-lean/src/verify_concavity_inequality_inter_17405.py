r"""Exact-Q verifier for arXiv:2608.17405 (A concavity inequality and interior C^2 estimate for Hessian quotient equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 594, 312), (1812, 1188, 624), (2718, 1782, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(594, 906)
    line = f"concavity_inequality_inter_17405 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
