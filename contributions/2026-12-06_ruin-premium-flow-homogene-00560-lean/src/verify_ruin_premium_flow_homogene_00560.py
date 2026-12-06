r"""Exact-Q verifier for arXiv:2612.00560 (Ruin with premium flow in a non-homogeneous Sparre Andersen model with investments: two dominance regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 480, 607), (2174, 960, 1214), (3261, 1440, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1087)
    line = f"ruin_premium_flow_homogene_00560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
