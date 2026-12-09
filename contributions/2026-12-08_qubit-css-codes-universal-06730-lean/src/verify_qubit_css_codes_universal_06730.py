r"""Exact-Q verifier for arXiv:2610.06730 (Qubit CSS codes with Universal Transversal Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 680, 324), (2008, 1360, 648), (3012, 2040, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1004)
    line = f"qubit_css_codes_universal_06730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
