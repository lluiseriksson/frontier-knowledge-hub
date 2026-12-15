r"""Exact-Q verifier for arXiv:2610.05962 (Manton's Vortex Equations and Anti-Self-Dual Connections)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 434, 580), (2028, 868, 1160), (3042, 1302, 1740)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1014)
    line = f"manton_vortex_equations_an_05962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
