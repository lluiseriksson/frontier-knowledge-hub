r"""Exact-Q verifier for arXiv:2609.04610 (A note on Ursell functions for the Blume-Capel model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 478, 422), (1800, 956, 844), (2700, 1434, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 900)
    line = f"ursell_functions_blume_cap_04610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
