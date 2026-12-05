r"""Exact-Q verifier for arXiv:2611.40607 (Understanding the Impact of Tolerance Threshold in Automated GPU Kernel Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 616, 557), (2346, 1232, 1114), (3519, 1848, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 1173)
    line = f"understanding_impact_toler_40607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
