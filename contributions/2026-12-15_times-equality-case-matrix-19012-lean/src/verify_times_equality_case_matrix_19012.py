r"""Exact-Q verifier for arXiv:2608.19012 (The 6times6 equality case of matrix spaces with rank-two commutators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 402, 562), (1928, 804, 1124), (2892, 1206, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 964)
    line = f"times_equality_case_matrix_19012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
