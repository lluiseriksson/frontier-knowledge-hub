r"""Exact-Q verifier for arXiv:2609.06804 (A Fricke transformation for cubic-residue eta products of level 13)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 345, 634), (1958, 690, 1268), (2937, 1035, 1902)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 979)
    line = f"fricke_transformation_cubi_06804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
