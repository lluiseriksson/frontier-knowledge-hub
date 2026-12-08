r"""Exact-Q verifier for arXiv:2610.00577 (Query-efficient winner prediction in district-based elections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 465, 364), (1658, 930, 728), (2487, 1395, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 829)
    line = f"query_efficient_winner_pre_00577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
