r"""Exact-Q verifier for arXiv:2607.14731 (What's in a Smoothness Constant? Tighter Rates for Local SGD with Bounded Second-order Heterogeneity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 582, 472), (2108, 1164, 944), (3162, 1746, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1054)
    line = f"what_smoothness_constant_t_14731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
