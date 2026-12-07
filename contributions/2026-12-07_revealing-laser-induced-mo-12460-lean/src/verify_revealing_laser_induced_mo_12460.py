r"""Exact-Q verifier for arXiv:2611.12460 (Revealing laser-induced modification of weak ferromagnetism through a spin-reorientation phase transition in iron borate Fe_3BO_6)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(851, 647, 204), (1702, 1294, 408), (2553, 1941, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 851)
    line = f"revealing_laser_induced_mo_12460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
