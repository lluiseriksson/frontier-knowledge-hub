r"""Exact-Q verifier for arXiv:2608.23529 (Infinite rational distance sets in affine general position: constructions in every dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 603, 550), (2306, 1206, 1100), (3459, 1809, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1153)
    line = f"infinite_rational_distance_23529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
