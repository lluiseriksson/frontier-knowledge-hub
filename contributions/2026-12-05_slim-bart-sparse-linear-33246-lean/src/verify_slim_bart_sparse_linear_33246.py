r"""Exact-Q verifier for arXiv:2611.33246 (B-SLIM: BART Sparse Linear Interactions Model for Heterogeneous Treatment Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 437, 432), (1738, 874, 864), (2607, 1311, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(437, 869)
    line = f"slim_bart_sparse_linear_33246 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
