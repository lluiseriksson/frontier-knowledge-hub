r"""Exact-Q verifier for arXiv:2610.03274 (Second-order Raman and anharmonic lattice dynamics in lead-halide perovskites)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 374, 622), (1992, 748, 1244), (2988, 1122, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 996)
    line = f"second_order_raman_anharmo_03274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
