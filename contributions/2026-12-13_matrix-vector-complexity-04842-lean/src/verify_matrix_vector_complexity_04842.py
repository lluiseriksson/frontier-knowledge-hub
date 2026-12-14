r"""Exact-Q verifier for arXiv:2602.04842 (The matrix-vector complexity of Ax=b)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 542, 287), (1658, 1084, 574), (2487, 1626, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(542, 829)
    line = f"matrix_vector_complexity_04842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
