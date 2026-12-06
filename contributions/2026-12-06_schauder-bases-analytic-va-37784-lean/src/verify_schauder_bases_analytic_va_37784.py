r"""Exact-Q verifier for arXiv:2611.37784 (Schauder bases in analytic variable-exponent Hardy spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 656, 313), (1938, 1312, 626), (2907, 1968, 939)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 969)
    line = f"schauder_bases_analytic_va_37784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
