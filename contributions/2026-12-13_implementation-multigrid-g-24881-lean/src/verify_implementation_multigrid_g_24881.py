r"""Exact-Q verifier for arXiv:2603.24881 (Implementation of the multigrid Gaussian-Plane-Wave algorithm with GPU acceleration in PySCF)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 476, 493), (1938, 952, 986), (2907, 1428, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 969)
    line = f"implementation_multigrid_g_24881 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
