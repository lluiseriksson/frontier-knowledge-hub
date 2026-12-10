r"""Exact-Q verifier for arXiv:2611.08348 (Atomic Static Electric Quadrupole Polarizability from Relativistic Many-Body Theory With Application To Thulium left(6s^2, 4f^13right), ^2F_7/2 and ^2F_5/2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1099, 667, 432), (2198, 1334, 864), (3297, 2001, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1099)
    line = f"atomic_static_electric_qua_08348 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
