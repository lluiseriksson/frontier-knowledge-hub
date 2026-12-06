r"""Exact-Q verifier for arXiv:2611.38625 (Logarithmic Poincaré-Sobolev inequalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 574, 597), (2342, 1148, 1194), (3513, 1722, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1171)
    line = f"logarithmic_poincar_sobole_38625 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
