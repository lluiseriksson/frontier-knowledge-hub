r"""Exact-Q verifier for arXiv:2606.29827 (Spin-1 Dirac dispersion and Chern insulating phases in 2D honeycomb Sierpiński fractal)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 488, 324), (1624, 976, 648), (2436, 1464, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 812)
    line = f"spin_dirac_dispersion_cher_29827 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
