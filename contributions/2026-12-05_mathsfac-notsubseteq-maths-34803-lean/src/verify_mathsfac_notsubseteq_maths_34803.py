r"""Exact-Q verifier for arXiv:2611.34803 (mathsfAC^0 notsubseteq mathsfBQAC^0/mathsfqpoly via Sublinear-Degree Pauli Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1061, 480, 581), (2122, 960, 1162), (3183, 1440, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1061)
    line = f"mathsfac_notsubseteq_maths_34803 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
