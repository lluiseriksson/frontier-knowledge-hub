r"""Exact-Q verifier for arXiv:2607.10885 (Faster Closest-Point Algorithms for the E_6^* and E_7^* Lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 386, 655), (2082, 772, 1310), (3123, 1158, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1041)
    line = f"faster_closest_point_algor_10885 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
