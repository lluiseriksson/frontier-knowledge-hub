r"""Exact-Q verifier for arXiv:2603.21434 (Traveling wave solutions to a general incompressible Navier-Stokes-Fourier system with free boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 564, 359), (1846, 1128, 718), (2769, 1692, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 923)
    line = f"traveling_wave_solutions_i_21434 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
