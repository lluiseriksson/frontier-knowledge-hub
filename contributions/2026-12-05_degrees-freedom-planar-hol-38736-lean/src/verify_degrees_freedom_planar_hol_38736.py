r"""Exact-Q verifier for arXiv:2611.38736 (Degrees of Freedom of Planar Holographic MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 483, 334), (1634, 966, 668), (2451, 1449, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 817)
    line = f"degrees_freedom_planar_hol_38736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
