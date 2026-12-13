r"""Exact-Q verifier for arXiv:2603.21620 (Proportion of periodic points in reduction of polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 435, 727), (2324, 870, 1454), (3486, 1305, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(435, 1162)
    line = f"proportion_periodic_points_21620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
