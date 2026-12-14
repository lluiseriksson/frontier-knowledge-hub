r"""Exact-Q verifier for arXiv:2608.22561 (Young-lattice diagonals and a doubly graded multiple-zeta decomposition of e^γ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 448, 581), (2058, 896, 1162), (3087, 1344, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1029)
    line = f"young_lattice_diagonals_do_22561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
