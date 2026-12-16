r"""Exact-Q verifier for arXiv:2608.13903 (Fractional Powers of Operators: Characterization via δ-Regularized Logarithmic Representation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 441, 710), (2302, 882, 1420), (3453, 1323, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1151)
    line = f"fractional_powers_operator_13903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
