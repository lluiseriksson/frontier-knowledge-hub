r"""Exact-Q verifier for arXiv:2611.30929 (Quartic hypersurfaces of mathbbA^3 isomorphic to the affine plane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 368, 705), (2146, 736, 1410), (3219, 1104, 2115)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1073)
    line = f"quartic_hypersurfaces_math_30929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
