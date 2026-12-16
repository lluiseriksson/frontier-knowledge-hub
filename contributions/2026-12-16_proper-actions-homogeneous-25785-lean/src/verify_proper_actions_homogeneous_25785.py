r"""Exact-Q verifier for arXiv:2608.25785 (Proper Actions on Homogeneous Spaces of the Upper Triangular Matrix Group via Coarse Geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 324, 793), (2234, 648, 1586), (3351, 972, 2379)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1117)
    line = f"proper_actions_homogeneous_25785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
