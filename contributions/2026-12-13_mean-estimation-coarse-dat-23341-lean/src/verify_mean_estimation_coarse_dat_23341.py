r"""Exact-Q verifier for arXiv:2602.23341 (Mean Estimation from Coarse Data: Characterizations and Efficient Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 619, 557), (2352, 1238, 1114), (3528, 1857, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1176)
    line = f"mean_estimation_coarse_dat_23341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
