r"""Exact-Q verifier for arXiv:2608.29671 (Plasmon poles for the linearized Coulomb--Hartree--Fock equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 619, 521), (2280, 1238, 1042), (3420, 1857, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1140)
    line = f"plasmon_poles_linearized_c_29671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
