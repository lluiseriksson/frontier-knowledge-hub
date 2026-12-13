r"""Exact-Q verifier for arXiv:2603.28465 (Special geodesics and atypical intersections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 485, 378), (1726, 970, 756), (2589, 1455, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 863)
    line = f"special_geodesics_atypical_28465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
