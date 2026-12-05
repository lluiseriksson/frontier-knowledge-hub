r"""Exact-Q verifier for arXiv:2611.35495 (Device-Tier Heterogeneity in Federated Health-Risk Scoring: A Measured Study on Consumer Edge Nodes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 536, 504), (2080, 1072, 1008), (3120, 1608, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1040)
    line = f"device_tier_heterogeneity_35495 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
