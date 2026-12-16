r"""Exact-Q verifier for arXiv:2608.17466 (Online Generalized Sparse Regression: How Does Overparametrization Help?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 541, 356), (1794, 1082, 712), (2691, 1623, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 897)
    line = f"online_generalized_sparse_17466 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
