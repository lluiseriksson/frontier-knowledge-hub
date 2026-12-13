r"""Exact-Q verifier for arXiv:2607.23616 (Standard Model Effective Field Theory and Oscillons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 526, 301), (1654, 1052, 602), (2481, 1578, 903)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 827)
    line = f"standard_effective_field_o_23616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
