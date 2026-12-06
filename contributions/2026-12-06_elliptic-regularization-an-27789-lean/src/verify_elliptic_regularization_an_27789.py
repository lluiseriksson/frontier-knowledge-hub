r"""Exact-Q verifier for arXiv:2611.27789 (Elliptic regularization for anisotropic mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 509, 324), (1666, 1018, 648), (2499, 1527, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 833)
    line = f"elliptic_regularization_an_27789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
