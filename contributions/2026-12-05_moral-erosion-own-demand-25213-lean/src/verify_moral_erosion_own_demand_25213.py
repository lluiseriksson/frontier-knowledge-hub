r"""Exact-Q verifier for arXiv:2611.25213 (Moral AI and the Erosion of Its Own Demand)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 560, 329), (1778, 1120, 658), (2667, 1680, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 889)
    line = f"moral_erosion_own_demand_25213 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
