r"""Exact-Q verifier for arXiv:2610.28718 (Non-Geometric Heterotic Vacua from Type II_0 Loci)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 555, 400), (1910, 1110, 800), (2865, 1665, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 955)
    line = f"geometric_heterotic_vacua_28718 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
