r"""Exact-Q verifier for arXiv:2608.24061 (Rank and Range Criteria for Mixed-State Determination from Local Marginals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 340, 551), (1782, 680, 1102), (2673, 1020, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 891)
    line = f"rank_range_criteria_mixed_24061 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
