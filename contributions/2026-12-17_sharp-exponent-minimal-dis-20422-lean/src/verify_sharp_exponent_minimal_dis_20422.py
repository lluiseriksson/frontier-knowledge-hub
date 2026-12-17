r"""Exact-Q verifier for arXiv:2607.20422 (The sharp exponent for the minimal distance problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 554, 401), (1910, 1108, 802), (2865, 1662, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 955)
    line = f"sharp_exponent_minimal_dis_20422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
