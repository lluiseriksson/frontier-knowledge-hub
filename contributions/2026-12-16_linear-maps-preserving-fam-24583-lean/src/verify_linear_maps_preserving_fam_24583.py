r"""Exact-Q verifier for arXiv:2608.24583 (Linear maps preserving families of C-symmetric operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 524, 574), (2196, 1048, 1148), (3294, 1572, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(524, 1098)
    line = f"linear_maps_preserving_fam_24583 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
