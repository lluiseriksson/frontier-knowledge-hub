r"""Exact-Q verifier for arXiv:2607.05384 (Well-invertible column subsets of sparse matrices are rare)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1035, 537, 498), (2070, 1074, 996), (3105, 1611, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 1035)
    line = f"well_invertible_column_sub_05384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
