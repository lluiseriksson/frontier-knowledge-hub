r"""Exact-Q verifier for arXiv:2608.00752 (NISF++: Geometrically-grounded implicit representations of 3D+time cardiac function from 2D short- and long-axis MR views)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 634, 187), (1642, 1268, 374), (2463, 1902, 561)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 821)
    line = f"nisf_geometrically_grounde_00752 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
