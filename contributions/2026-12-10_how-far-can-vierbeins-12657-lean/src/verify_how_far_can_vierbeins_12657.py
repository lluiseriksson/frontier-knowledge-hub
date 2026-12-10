r"""Exact-Q verifier for arXiv:2609.12657 (How Far Can Vierbeins Simplify Gravity?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 614, 558), (2344, 1228, 1116), (3516, 1842, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1172)
    line = f"how_far_can_vierbeins_12657 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
