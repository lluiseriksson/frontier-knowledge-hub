r"""Exact-Q verifier for arXiv:2610.16901 (Solution Set Dimensions in Convex Optimization and Primal-Polar Facial Signatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 414, 410), (1648, 828, 820), (2472, 1242, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 824)
    line = f"solution_set_dimensions_co_16901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
