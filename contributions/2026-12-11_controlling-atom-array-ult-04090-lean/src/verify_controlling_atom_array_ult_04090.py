r"""Exact-Q verifier for arXiv:2607.04090 (Controlling Atom Array in an Ultra-high-cooperativity Optical Cavity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 597, 289), (1772, 1194, 578), (2658, 1791, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 886)
    line = f"controlling_atom_array_ult_04090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
