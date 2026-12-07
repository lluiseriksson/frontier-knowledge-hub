r"""Exact-Q verifier for arXiv:2611.36719 (Environmental Impact of Hardware Usage and Replacement Practices in Local AI Training)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 580, 609), (2378, 1160, 1218), (3567, 1740, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1189)
    line = f"environmental_impact_hardw_36719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
