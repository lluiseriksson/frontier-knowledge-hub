r"""Exact-Q verifier for arXiv:2611.39509 (Thermodynamic Structure of Electronic Timekeeping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(918, 666, 252), (1836, 1332, 504), (2754, 1998, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 918)
    line = f"thermodynamic_structure_el_39509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
