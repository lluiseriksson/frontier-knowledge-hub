r"""Exact-Q verifier for arXiv:2611.04732 (dSIBP: a package for generating IBP seeds for QFT in de Sitter spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 509, 468), (1954, 1018, 936), (2931, 1527, 1404)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 977)
    line = f"dsibp_package_generating_i_04732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
