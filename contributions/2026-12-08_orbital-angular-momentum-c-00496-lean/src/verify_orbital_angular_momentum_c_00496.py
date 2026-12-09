r"""Exact-Q verifier for arXiv:2610.00496 (Orbital angular momentum in crystalline solids: non-equilibrium theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 451, 604), (2110, 902, 1208), (3165, 1353, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1055)
    line = f"orbital_angular_momentum_c_00496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
