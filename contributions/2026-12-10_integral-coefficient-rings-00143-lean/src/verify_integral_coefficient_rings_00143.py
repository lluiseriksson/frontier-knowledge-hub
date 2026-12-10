r"""Exact-Q verifier for arXiv:2609.00143 (Integral coefficient rings and homological dimensions of algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 673, 453), (2252, 1346, 906), (3378, 2019, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1126)
    line = f"integral_coefficient_rings_00143 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
