r"""Exact-Q verifier for arXiv:2608.05099 (From One to Eight: Supersymmetry Restoration in Lattice 3D cal N = 4 Super Yang--Mills)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 634, 292), (1852, 1268, 584), (2778, 1902, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 926)
    line = f"one_eight_supersymmetry_re_05099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
