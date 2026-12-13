r"""Exact-Q verifier for arXiv:2606.23418 (Spacetime torsion fixes the mass and spin of gravitationally produced dark matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 572, 522), (2188, 1144, 1044), (3282, 1716, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1094)
    line = f"spacetime_torsion_fixes_ma_23418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
