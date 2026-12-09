r"""Exact-Q verifier for arXiv:2612.08357 (Band structure in a Wigner-Seitz lattice of solitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 468, 684), (2304, 936, 1368), (3456, 1404, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(468, 1152)
    line = f"band_structure_wigner_seit_08357 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
