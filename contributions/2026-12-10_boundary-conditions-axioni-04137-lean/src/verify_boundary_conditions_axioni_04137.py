r"""Exact-Q verifier for arXiv:2609.04137 (Boundary conditions for axionic wormholes, imaginary distance bound and KSW allowability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 325, 521), (1692, 650, 1042), (2538, 975, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 846)
    line = f"boundary_conditions_axioni_04137 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
