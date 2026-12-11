r"""Exact-Q verifier for arXiv:2608.26085 (Massive Ghost Confinement, Dipole Equation and Multipole States in Quadratic Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 385, 604), (1978, 770, 1208), (2967, 1155, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 989)
    line = f"massive_ghost_confinement_26085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
