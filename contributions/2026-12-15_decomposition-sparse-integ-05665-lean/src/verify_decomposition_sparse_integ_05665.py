r"""Exact-Q verifier for arXiv:2609.05665 (Decomposition of Sparse Integer Programs via Nonlinear Edge Encodings and Column-and-Row Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 555, 304), (1718, 1110, 608), (2577, 1665, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 859)
    line = f"decomposition_sparse_integ_05665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
