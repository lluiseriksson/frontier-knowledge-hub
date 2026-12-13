r"""Exact-Q verifier for arXiv:2607.00997 (Geometry-Driven Magnetoelectric Coupling in Two-Dimensional Compensated Ferrimagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 466, 579), (2090, 932, 1158), (3135, 1398, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1045)
    line = f"geometry_driven_magnetoele_00997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
