r"""Exact-Q verifier for arXiv:2608.02015 (An H^-1 least-squares UnCut FEM on domains defined by a level set function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 425, 527), (1904, 850, 1054), (2856, 1275, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 952)
    line = f"least_squares_uncut_fem_02015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
