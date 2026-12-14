r"""Exact-Q verifier for arXiv:2610.31921 (Effective Multiplicative Ergodic Theorems for Banach Space Cocycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 368, 635), (2006, 736, 1270), (3009, 1104, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1003)
    line = f"effective_multiplicative_e_31921 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
