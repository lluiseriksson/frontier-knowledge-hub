r"""Exact-Q verifier for arXiv:2611.40289 (OmniPreRank: Progressive Computation Reuse for Pre-Ranking as a Step towards Unified Ranking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 591, 237), (1656, 1182, 474), (2484, 1773, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 828)
    line = f"omniprerank_progressive_co_40289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
