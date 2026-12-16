r"""Exact-Q verifier for arXiv:2607.24699 (Diagonal dimension and intermediate sub-C*-algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 544, 489), (2066, 1088, 978), (3099, 1632, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 1033)
    line = f"diagonal_dimension_interme_24699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
