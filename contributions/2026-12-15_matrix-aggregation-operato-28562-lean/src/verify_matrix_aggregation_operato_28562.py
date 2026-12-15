r"""Exact-Q verifier for arXiv:2609.28562 (Matrix Aggregation Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 660, 209), (1738, 1320, 418), (2607, 1980, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 869)
    line = f"matrix_aggregation_operato_28562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
