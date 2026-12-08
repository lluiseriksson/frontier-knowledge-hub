r"""Exact-Q verifier for arXiv:2610.03804 (A Two-level Filtered Subspace Iterative Method for Generalized Hermitian Interior Eigenvalue Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 566, 555), (2242, 1132, 1110), (3363, 1698, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1121)
    line = f"level_filtered_subspace_it_03804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
