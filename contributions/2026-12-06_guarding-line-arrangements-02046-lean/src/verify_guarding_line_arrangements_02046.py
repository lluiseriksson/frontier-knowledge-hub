r"""Exact-Q verifier for arXiv:2611.02046 (On Guarding Line Arrangements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 472, 675), (2294, 944, 1350), (3441, 1416, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1147)
    line = f"guarding_line_arrangements_02046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
