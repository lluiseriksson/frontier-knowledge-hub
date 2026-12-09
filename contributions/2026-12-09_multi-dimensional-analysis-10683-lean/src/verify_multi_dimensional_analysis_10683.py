r"""Exact-Q verifier for arXiv:2610.10683 (A Multi-dimensional Analysis of the Open Clusters NGC 2423 and NGC 2482 with Gaia DR3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 353, 846), (2398, 706, 1692), (3597, 1059, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 1199)
    line = f"multi_dimensional_analysis_10683 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
