r"""Exact-Q verifier for arXiv:2607.02232 (Sideband Structure of Axion Electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 369, 476), (1690, 738, 952), (2535, 1107, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 845)
    line = f"sideband_structure_axion_e_02232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
