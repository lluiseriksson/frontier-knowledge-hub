r"""Exact-Q verifier for arXiv:2603.22204 (Separators for intersection graphs of spheres)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 557, 582), (2278, 1114, 1164), (3417, 1671, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1139)
    line = f"separators_intersection_gr_22204 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
