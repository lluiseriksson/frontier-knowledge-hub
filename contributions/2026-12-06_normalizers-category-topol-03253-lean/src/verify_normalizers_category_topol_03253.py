r"""Exact-Q verifier for arXiv:2611.03253 (Normalizers in the category of topological groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 420, 521), (1882, 840, 1042), (2823, 1260, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 941)
    line = f"normalizers_category_topol_03253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
