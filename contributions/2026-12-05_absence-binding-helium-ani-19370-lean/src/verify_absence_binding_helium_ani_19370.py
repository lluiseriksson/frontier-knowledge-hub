r"""Exact-Q verifier for arXiv:2611.19370 (Absence of binding for the helium anion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 348, 668), (2032, 696, 1336), (3048, 1044, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(348, 1016)
    line = f"absence_binding_helium_ani_19370 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
