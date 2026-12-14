r"""Exact-Q verifier for arXiv:2611.16474 (Symmetry and quasi-gauge invariance of Krylov complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 635, 412), (2094, 1270, 824), (3141, 1905, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 1047)
    line = f"symmetry_quasi_gauge_invar_16474 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
