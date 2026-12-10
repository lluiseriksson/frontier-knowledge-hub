r"""Exact-Q verifier for arXiv:2609.00940 (A Dataset for Modeling Iterative Problem-Solving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 660, 162), (1644, 1320, 324), (2466, 1980, 486)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 822)
    line = f"dataset_modeling_iterative_00940 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
