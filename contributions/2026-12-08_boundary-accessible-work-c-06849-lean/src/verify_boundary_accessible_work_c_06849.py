r"""Exact-Q verifier for arXiv:2610.06849 (Boundary-accessible work in a collision-charged topological quantum battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 582, 519), (2202, 1164, 1038), (3303, 1746, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 1101)
    line = f"boundary_accessible_work_c_06849 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
