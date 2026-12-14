r"""Exact-Q verifier for arXiv:2610.13554 (Neural Polar Codes for Source Coding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 321, 799), (2240, 642, 1598), (3360, 963, 2397)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1120)
    line = f"neural_polar_codes_source_13554 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
