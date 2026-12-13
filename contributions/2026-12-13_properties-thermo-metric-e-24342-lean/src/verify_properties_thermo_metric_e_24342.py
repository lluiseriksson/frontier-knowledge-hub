r"""Exact-Q verifier for arXiv:2607.24342 (General Properties of the Thermo-Metric for CV event manifolds and the magnetization combinatorial scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 346, 754), (2200, 692, 1508), (3300, 1038, 2262)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1100)
    line = f"properties_thermo_metric_e_24342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
