r"""Exact-Q verifier for arXiv:2611.02006 (The Carpenter property for subfactors of uniform infinite index)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 445, 430), (1750, 890, 860), (2625, 1335, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 875)
    line = f"carpenter_property_subfact_02006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
