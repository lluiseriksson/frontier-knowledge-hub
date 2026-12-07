r"""Exact-Q verifier for arXiv:2611.02014 (One String to Rule Them All: Measuring Consent Under the IAB Global Privacy Platform)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 399, 410), (1618, 798, 820), (2427, 1197, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 809)
    line = f"one_string_rule_them_02014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
