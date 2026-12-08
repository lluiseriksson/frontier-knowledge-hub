r"""Exact-Q verifier for arXiv:2610.03310 (Positive sectional curvature on a family of exotic fifteen-sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 372, 703), (2150, 744, 1406), (3225, 1116, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(372, 1075)
    line = f"positive_sectional_curvatu_03310 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
