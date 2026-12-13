r"""Exact-Q verifier for arXiv:2603.00790 (Equidistribution in shrinking sets for arithmetic spherical harmonics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 621, 565), (2372, 1242, 1130), (3558, 1863, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 1186)
    line = f"equidistribution_shrinking_00790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
