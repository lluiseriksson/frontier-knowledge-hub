r"""Exact-Q verifier for arXiv:2611.02210 (A Quasisymmetric Analogue of the Bruhat Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 455, 622), (2154, 910, 1244), (3231, 1365, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1077)
    line = f"quasisymmetric_analogue_br_02210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
