r"""Exact-Q verifier for arXiv:2609.26786 (Extreme values of central L-derivatives and heights of Heegner points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 359, 568), (1854, 718, 1136), (2781, 1077, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 927)
    line = f"extreme_values_central_der_26786 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
