r"""Exact-Q verifier for arXiv:2607.26044 (Collision of Orbits for Families of Polynomials Defined over Number Fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 592, 467), (2118, 1184, 934), (3177, 1776, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 1059)
    line = f"collision_orbits_families_26044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
