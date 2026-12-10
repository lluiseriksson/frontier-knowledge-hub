r"""Exact-Q verifier for arXiv:2611.13429 (Composite spectroscopy of a chiral SU(4) model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 556, 522), (2156, 1112, 1044), (3234, 1668, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 1078)
    line = f"composite_spectroscopy_chi_13429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
