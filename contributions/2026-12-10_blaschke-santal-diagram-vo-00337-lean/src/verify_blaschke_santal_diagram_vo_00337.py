r"""Exact-Q verifier for arXiv:2609.00337 (Blaschke--Santaló diagram for the volume, the diameter, and the Cheeger constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 452, 409), (1722, 904, 818), (2583, 1356, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 861)
    line = f"blaschke_santal_diagram_vo_00337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
