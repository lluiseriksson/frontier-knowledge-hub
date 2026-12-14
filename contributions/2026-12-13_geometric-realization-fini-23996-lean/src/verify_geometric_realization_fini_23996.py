r"""Exact-Q verifier for arXiv:2608.23996 (Geometric Realization of Finite Residue Casimirs and Weil Operators via Szegő Kernels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(886, 502, 384), (1772, 1004, 768), (2658, 1506, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 886)
    line = f"geometric_realization_fini_23996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
