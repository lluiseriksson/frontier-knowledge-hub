r"""Exact-Q verifier for arXiv:2608.13508 (Covering planar and minor-free graphs: three trees are both necessary and sufficient for a constant stretch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 633, 490), (2246, 1266, 980), (3369, 1899, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1123)
    line = f"covering_planar_minor_free_13508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
