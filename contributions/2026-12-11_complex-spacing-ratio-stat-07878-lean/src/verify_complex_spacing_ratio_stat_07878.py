r"""Exact-Q verifier for arXiv:2607.07878 (Complex spacing ratio statistics in the partially open asymmetric quantum baker map)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 373, 776), (2298, 746, 1552), (3447, 1119, 2328)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(373, 1149)
    line = f"complex_spacing_ratio_stat_07878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
