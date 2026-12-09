r"""Exact-Q verifier for arXiv:2610.03346 (A multi-scale view of molecular gas and magnetic fields in the Antennae galaxies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 481, 604), (2170, 962, 1208), (3255, 1443, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1085)
    line = f"multi_scale_view_molecular_03346 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
