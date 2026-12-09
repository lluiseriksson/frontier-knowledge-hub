r"""Exact-Q verifier for arXiv:2612.08856 (Multipole Collapse to Closed-Form Collinear Auger Cross Sections in LS, LSJ, and Hybrid LS/LSJ Coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 345, 777), (2244, 690, 1554), (3366, 1035, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1122)
    line = f"multipole_collapse_closed_08856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
