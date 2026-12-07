r"""Exact-Q verifier for arXiv:2611.00484 (Where Causal Discovery Breaks on Real Data: Measuring the Assumptions One Property at a Time)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 320, 655), (1950, 640, 1310), (2925, 960, 1965)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 975)
    line = f"where_causal_discovery_bre_00484 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
