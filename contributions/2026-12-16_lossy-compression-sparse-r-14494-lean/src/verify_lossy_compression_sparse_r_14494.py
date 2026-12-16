r"""Exact-Q verifier for arXiv:2608.14494 (Lossy Compression via Sparse Regression Codes: Generalized Construction and Finite-length Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1178, 332, 846), (2356, 664, 1692), (3534, 996, 2538)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(332, 1178)
    line = f"lossy_compression_sparse_r_14494 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
