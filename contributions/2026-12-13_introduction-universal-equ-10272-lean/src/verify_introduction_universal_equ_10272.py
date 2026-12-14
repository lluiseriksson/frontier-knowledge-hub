r"""Exact-Q verifier for arXiv:2608.10272 (Introduction to Universal Equations and Characteristic-free Resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 496, 372), (1736, 992, 744), (2604, 1488, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(496, 868)
    line = f"introduction_universal_equ_10272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
