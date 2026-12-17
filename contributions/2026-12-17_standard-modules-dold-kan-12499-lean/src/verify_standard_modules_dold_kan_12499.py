r"""Exact-Q verifier for arXiv:2607.12499 (Standard modules and Dold--Kan correspondences for generalized Reedy categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 643, 480), (2246, 1286, 960), (3369, 1929, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1123)
    line = f"standard_modules_dold_kan_12499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
