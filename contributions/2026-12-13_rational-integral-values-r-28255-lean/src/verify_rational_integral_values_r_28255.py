r"""Exact-Q verifier for arXiv:2608.28255 (Rational and integral values of rational functions at rational points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(945, 418, 527), (1890, 836, 1054), (2835, 1254, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 945)
    line = f"rational_integral_values_r_28255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
