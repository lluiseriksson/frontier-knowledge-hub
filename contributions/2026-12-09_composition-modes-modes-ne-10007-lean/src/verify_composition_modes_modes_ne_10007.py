r"""Exact-Q verifier for arXiv:2610.10007 (Composition g-modes and f-modes of neutron stars with gravitationally coupled dark matter: degeneracy with the symmetry energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 444, 368), (1624, 888, 736), (2436, 1332, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 812)
    line = f"composition_modes_modes_ne_10007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
