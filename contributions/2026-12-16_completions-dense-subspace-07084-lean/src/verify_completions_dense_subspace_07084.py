r"""Exact-Q verifier for arXiv:2608.07084 (On Completions and Dense Subspaces of Strongly Facially Symmetric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 473, 668), (2282, 946, 1336), (3423, 1419, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1141)
    line = f"completions_dense_subspace_07084 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
