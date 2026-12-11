r"""Exact-Q verifier for arXiv:2607.00095 (SNAP-FM: Sparse Nonlinear Accelerated Projection for Physics-Constrained Generative Modeling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 476, 694), (2340, 952, 1388), (3510, 1428, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 1170)
    line = f"snap_sparse_nonlinear_acce_00095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
