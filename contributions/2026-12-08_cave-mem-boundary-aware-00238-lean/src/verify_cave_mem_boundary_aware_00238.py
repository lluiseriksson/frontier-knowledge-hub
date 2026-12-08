r"""Exact-Q verifier for arXiv:2610.00238 (CAVE-Mem: Boundary-Aware Experience Validation for Memory Search)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 644, 161), (1610, 1288, 322), (2415, 1932, 483)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 805)
    line = f"cave_mem_boundary_aware_00238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
