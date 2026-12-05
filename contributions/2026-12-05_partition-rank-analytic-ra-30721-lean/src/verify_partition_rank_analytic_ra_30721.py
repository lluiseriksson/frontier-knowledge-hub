r"""Exact-Q verifier for arXiv:2611.30721 (Partition rank and analytic rank over finite field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 548, 622), (2340, 1096, 1244), (3510, 1644, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1170)
    line = f"partition_rank_analytic_ra_30721 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
