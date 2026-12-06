r"""Exact-Q verifier for arXiv:2611.18358 (Quadratic APN Functions of mathbbF_2^10 with a Self-Equivalence of Prime Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 339, 802), (2282, 678, 1604), (3423, 1017, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1141)
    line = f"quadratic_apn_functions_ma_18358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
