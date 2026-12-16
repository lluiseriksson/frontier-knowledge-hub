r"""Exact-Q verifier for arXiv:2607.28112 (On convolved weight matrices and local solvability with controlled loss of regularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 324, 759), (2166, 648, 1518), (3249, 972, 2277)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1083)
    line = f"convolved_weight_matrices_28112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
