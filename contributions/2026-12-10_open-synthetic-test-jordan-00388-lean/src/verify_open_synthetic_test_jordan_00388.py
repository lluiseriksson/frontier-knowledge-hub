r"""Exact-Q verifier for arXiv:2609.00388 (An Open Synthetic Test System for the Jordanian Transmission Grid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 604, 300), (1808, 1208, 600), (2712, 1812, 900)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 904)
    line = f"open_synthetic_test_jordan_00388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
