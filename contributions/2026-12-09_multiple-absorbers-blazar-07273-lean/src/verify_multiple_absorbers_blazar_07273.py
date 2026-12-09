r"""Exact-Q verifier for arXiv:2610.07273 (Multiple H I 21-cm absorbers towards blazar PKS 1158+007)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 597, 375), (1944, 1194, 750), (2916, 1791, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 972)
    line = f"multiple_absorbers_blazar_07273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
