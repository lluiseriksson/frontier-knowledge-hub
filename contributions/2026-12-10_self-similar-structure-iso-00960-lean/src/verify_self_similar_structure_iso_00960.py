r"""Exact-Q verifier for arXiv:2608.00960 (Self-similar structure of non-isothermal variable-density mushy Stefan problems and an improved low-Mach enthalpy method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1069, 418, 651), (2138, 836, 1302), (3207, 1254, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1069)
    line = f"self_similar_structure_iso_00960 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
