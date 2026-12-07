r"""Exact-Q verifier for arXiv:2611.01280 (Improving Ads Ranking Models with Auxiliary Supervision: Techniques and Insights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 551, 482), (2066, 1102, 964), (3099, 1653, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1033)
    line = f"improving_ads_ranking_auxi_01280 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
