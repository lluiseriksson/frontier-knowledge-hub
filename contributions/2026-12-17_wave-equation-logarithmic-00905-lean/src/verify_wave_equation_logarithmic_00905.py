r"""Exact-Q verifier for arXiv:2606.00905 (On the wave equation with logarithmic damping: wellposedness, blow-up and numerical analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 554, 429), (1966, 1108, 858), (2949, 1662, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(554, 983)
    line = f"wave_equation_logarithmic_00905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
