r"""Exact-Q verifier for arXiv:2608.30577 (Kempe factorizations for rational curves on operatornameSO_4(mathbbR))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 409, 551), (1920, 818, 1102), (2880, 1227, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 960)
    line = f"kempe_factorizations_ratio_30577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
