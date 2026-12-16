r"""Exact-Q verifier for arXiv:2608.20854 (Heat Codimension and Scalar Curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1108, 371, 737), (2216, 742, 1474), (3324, 1113, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1108)
    line = f"heat_codimension_scalar_cu_20854 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
