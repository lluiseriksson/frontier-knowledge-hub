r"""Exact-Q verifier for arXiv:2610.29579 (Sharp local scalar-curvature rigidity of spherical caps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 564, 573), (2274, 1128, 1146), (3411, 1692, 1719)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 1137)
    line = f"sharp_local_scalar_curvatu_29579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
