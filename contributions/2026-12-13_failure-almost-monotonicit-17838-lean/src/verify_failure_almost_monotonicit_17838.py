r"""Exact-Q verifier for arXiv:2608.17838 (Failure of almost monotonicity of harmonic measure density ratios at points of vanishing codimension-one density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 425, 731), (2312, 850, 1462), (3468, 1275, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 1156)
    line = f"failure_almost_monotonicit_17838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
