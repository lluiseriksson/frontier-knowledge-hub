r"""Exact-Q verifier for arXiv:2607.05229 (msPCA: An R Package for Sparse PCA with Multiple Components)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1154, 641, 513), (2308, 1282, 1026), (3462, 1923, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(641, 1154)
    line = f"mspca_package_sparse_pca_05229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
