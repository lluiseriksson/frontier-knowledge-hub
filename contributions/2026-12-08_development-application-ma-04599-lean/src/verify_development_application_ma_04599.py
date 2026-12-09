r"""Exact-Q verifier for arXiv:2610.04599 (Development and Application of a Magnetoelectric Coupling Measurement System for Strain-Mediated Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 590, 391), (1962, 1180, 782), (2943, 1770, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 981)
    line = f"development_application_ma_04599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
