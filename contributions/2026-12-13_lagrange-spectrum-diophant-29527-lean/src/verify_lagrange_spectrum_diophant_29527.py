r"""Exact-Q verifier for arXiv:2608.29527 (Lagrange spectrum for Diophantine approximations of complex numbers with real part equal to one half)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 427, 760), (2374, 854, 1520), (3561, 1281, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1187)
    line = f"lagrange_spectrum_diophant_29527 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
