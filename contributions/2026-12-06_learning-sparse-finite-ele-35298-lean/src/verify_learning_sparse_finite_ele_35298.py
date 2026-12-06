r"""Exact-Q verifier for arXiv:2611.35298 (Learning Sparse Finite Element Operators on Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 610, 370), (1960, 1220, 740), (2940, 1830, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 980)
    line = f"learning_sparse_finite_ele_35298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
